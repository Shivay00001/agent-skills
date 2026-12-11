#!/usr/bin/env bash
# quick_scan.sh — fast defensive scan of a repo you own. Usage: bash quick_scan.sh [path]
# Findings are leads, not verdicts: triage each. Exit code 1 if a high-signal secret pattern is found.
ROOT="${1:-.}"; cd "$ROOT" || exit 2
EX=(--exclude-dir=node_modules --exclude-dir=.git --exclude-dir=dist --exclude-dir=build --exclude-dir=.next --exclude-dir=venv --exclude-dir=.venv --exclude-dir=vendor --exclude=*.lock --exclude=package-lock.json --exclude=*.min.js --exclude=*.map)
HIGH=0
sec(){ printf "\n== %s ==\n" "$1"; }
g(){ grep -rInE "${EX[@]}" "$@" . 2>/dev/null | head -"${LIMIT:-40}"; }

sec "SECRETS (high-signal patterns)"
PATS='AKIA[0-9A-Z]{16}|ASIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|sk_live_[0-9a-zA-Z]{20,}|rk_live_[0-9a-zA-Z]{20,}|sk-[A-Za-z0-9]{32,}|sk-ant-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{50,}|xox[baprs]-[A-Za-z0-9-]{10,}|SG\.[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{16,}|-----BEGIN (RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----|rzp_live_[A-Za-z0-9]{10,}|mongodb(\+srv)?://[^ "]+:[^ "]+@|postgres(ql)?://[^ "]+:[^ "]+@'
OUT=$(g "$PATS"); if [ -n "$OUT" ]; then echo "$OUT"; HIGH=1; else echo "none"; fi

sec "SECRETS (generic assignments)"
LIMIT=25 g "(api[_-]?key|secret|token|passwd|password|private[_-]?key|client[_-]?secret)[\"']?[[:space:]]*[:=][[:space:]]*[\"'][^\"' ]{8,}[\"']" | grep -viE "example|placeholder|your[_-]|xxx|changeme|process\.env|os\.environ|<.*>" || true

sec "SENSITIVE FILES PRESENT"
find . -not -path "./node_modules/*" -not -path "./.git/*" \( -name ".env" -o -name ".env.*" -o -name "*.pem" -o -name "*.p12" -o -name "*.pfx" -o -name "id_rsa" -o -name "*.keystore" -o -name "*.jks" -o -name "serviceAccount*.json" -o -name "credentials*.json" -o -name "*.sql" -o -name "*.bak" -o -name "*.dump" -o -name ".htpasswd" \) 2>/dev/null | grep -v "\.env\.example" | head -30
if [ -d .git ]; then git ls-files 2>/dev/null | grep -E "(^|/)\.env($|\.)|\.pem$|id_rsa|serviceAccount" | grep -v example | sed 's/^/TRACKED IN GIT: /'; fi
if [ -f .gitignore ]; then grep -qE "^\.env" .gitignore || echo "WARN: .env not in .gitignore"; else echo "WARN: no .gitignore"; fi

sec "DANGEROUS SINKS (code exec / injection / XSS)"
LIMIT=60 g "eval\(|new Function\(|child_process|execSync\(|shell=True|os\.system\(|pickle\.loads?\(|yaml\.load\(|unserialize\(|innerHTML|outerHTML|document\.write\(|dangerouslySetInnerHTML|v-html|bypassSecurityTrust|render_template_string|mark_safe|vm\.runIn"

sec "SQL BUILT BY CONCATENATION / F-STRINGS"
LIMIT=40 g "(SELECT|INSERT|UPDATE|DELETE)[^;]{0,80}(\+[[:space:]]*[a-zA-Z_]|\\$\{|%s[\"'][[:space:]]*%|\.format\(|f[\"'])" --include=*.js --include=*.ts --include=*.py --include=*.php --include=*.java --include=*.rb --include=*.go

sec "WEAK CRYPTO / RANDOMNESS / TLS OFF"
LIMIT=40 g "createHash\(['\"](md5|sha1)['\"]\)|hashlib\.(md5|sha1)\(|Math\.random\(\)|rejectUnauthorized:[[:space:]]*false|verify[[:space:]]*=[[:space:]]*False|InsecureSkipVerify|NODE_TLS_REJECT_UNAUTHORIZED|createCipher\(|AES/ECB"

sec "CONFIG SMELLS (CORS / DEBUG / COOKIES / JWT / RULES)"
LIMIT=40 g "origin:[[:space:]]*['\"]\*['\"]|Access-Control-Allow-Origin['\"]?[[:space:]]*[:,][[:space:]]*['\"]?\*|DEBUG[[:space:]]*=[[:space:]]*True|APP_DEBUG[[:space:]]*=[[:space:]]*true|app\.run\(.*debug=True|httpOnly:[[:space:]]*false|secure:[[:space:]]*false|jwt\.decode\(.*verify[[:space:]]*=[[:space:]]*False|ignoreExpiration:[[:space:]]*true|allow read, write: if true|using[[:space:]]*\([[:space:]]*true[[:space:]]*\)|ALLOWED_HOSTS[[:space:]]*=[[:space:]]*\[['\"]\*"

sec "SSRF / OPEN REDIRECT / PATH TRAVERSAL LEADS"
LIMIT=40 g "(axios|fetch|requests\.(get|post)|urlopen|got)\([[:space:]]*(req\.|request\.|params|query|body|input)|res\.redirect\([[:space:]]*req\.|sendFile\([[:space:]]*req\.|readFile(Sync)?\([[:space:]]*(req|params)"

sec "FRONTEND SECRET EXPOSURE (public env prefixes)"
LIMIT=25 g "(NEXT_PUBLIC|VITE|REACT_APP|EXPO_PUBLIC)_[A-Z_]*(SECRET|PRIVATE|SERVICE_ROLE|PASSWORD|ADMIN)"
LIMIT=10 g "service_role"

sec "DOCKER / CI / IAC"
for f in $(find . -name Dockerfile -not -path "./node_modules/*" 2>/dev/null | head -10); do
  echo "-- $f"; grep -qiE "^USER " "$f" || echo "  WARN: runs as root (no USER)"
  grep -nE "ADD http|curl .*\| *(sh|bash)|:latest|ENV .*(KEY|SECRET|PASSWORD|TOKEN)|ARG .*(KEY|SECRET|PASSWORD|TOKEN)" "$f" | sed 's/^/  /'
done
LIMIT=25 g "pull_request_target|github\.event\.(issue|pull_request|comment|head_commit)\.[a-z_.]*(title|body|message|ref|name)|permissions:[[:space:]]*write-all" --include=*.yml --include=*.yaml
LIMIT=20 g "0\.0\.0\.0/0|\"Action\":[[:space:]]*\"\*\"|\"Resource\":[[:space:]]*\"\*\"|privileged:[[:space:]]*true|hostNetwork:[[:space:]]*true"

sec "HARDCODED 3P KEYS CALLED FROM CLIENT CODE (should be backend proxy)"
LIMIT=30 g "(Authorization|Bearer|x-api-key|api[_-]?key)[^\n]{0,60}(openai|anthropic|gemini|twilio|sendgrid|razorpay|stripe|resend|mailgun|groq|cohere|replicate|huggingface)" --include=*.jsx --include=*.tsx --include=*.vue --include=*.svelte --include=*.html --include=*.js
LIMIT=30 g "api\.(openai|anthropic)\.com|generativelanguage\.googleapis\.com|api\.groq\.com|api\.twilio\.com|api\.sendgrid\.com" --include=*.jsx --include=*.tsx --include=*.vue --include=*.html --include=*.svelte

sec "BUILT BUNDLE SECRET CHECK (dist/build/.next/static)"
for d in dist build .next/static out public; do [ -d "$d" ] && grep -rIlE "sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|service_role|BEGIN (RSA |EC )?PRIVATE KEY|rzp_live_|sk_live_" "$d" 2>/dev/null | sed "s/^/BUNDLE LEAK: /" | head -10; done

sec "RATE-LIMIT / BRUTE-FORCE LEADS (auth-like routes; verify limiter exists)"
LIMIT=20 g "(login|signin|signup|register|otp|verify|reset|forgot|password|send-?sms|send-?email|contact)" --include=*.js --include=*.ts --include=*.py --include=*.php | grep -E "(app|router|@app|@router|Route)" | head -20
if ! grep -rqiE "rate[-_ ]?limit|slowapi|flask-limiter|throttle|express-rate-limit|upstash/ratelimit|bottleneck|limiter" $(ls -d src app server api pages routes 2>/dev/null) package.json requirements.txt 2>/dev/null; then echo "WARN: no rate-limit library/middleware detected"; fi

sec "URL / ID GUESSING & REDIRECT LEADS"
LIMIT=25 g "AUTO_INCREMENT|SERIAL PRIMARY KEY|autoIncrement|IntegerField\(primary_key|:id'|/:id\b|params\.id\b" --include=*.js --include=*.ts --include=*.py --include=*.sql | head -25
LIMIT=15 g "(redirect|next|return_?to|callback|continue)=[^&]*http|window\.location(\.href)?[[:space:]]*=[[:space:]]*(params|query|search|location\.hash)"

sec "EFFICIENCY / SCALE LEADS (N+1, unbounded, no timeout, polling)"
LIMIT=25 g "(for|forEach|map)\b[^\n]{0,80}await[^\n]{0,60}(find|query|select|fetch|get)\(" --include=*.js --include=*.ts
LIMIT=20 g "SELECT \*|\.find\(\{\}\)|findAll\(\)|objects\.all\(\)|\.limit\([[:space:]]*(req|params|query)" --include=*.js --include=*.ts --include=*.py --include=*.php
LIMIT=20 g "setInterval\([^)]{0,80}(fetch|axios|query)|while[[:space:]]*\([[:space:]]*true" --include=*.js --include=*.ts --include=*.jsx --include=*.tsx
LIMIT=20 g "(requests\.(get|post)\([^)]*\)(?!.*timeout))" -P --include=*.py 2>/dev/null | grep -v timeout | head -15

sec "REDIS / DB EXPOSURE CONFIG"
LIMIT=15 g "redis://[^:@/ ]*@?[^ ]*0\.0\.0\.0|bind[[:space:]]+0\.0\.0\.0|protected-mode[[:space:]]+no|requirepass[[:space:]]*$|\"6379:6379\"|\"27017:27017\"|\"5432:5432\"|\"3306:3306\"" --include=*.yml --include=*.yaml --include=*.conf --include=*.env --include=*.json --include=Dockerfile --include=*.tf

sec "BLOAT / OVERCODING LEADS (delete candidates)"
echo "-- largest source files (>500 lines)"; find . -type f \( -name "*.js" -o -name "*.ts" -o -name "*.tsx" -o -name "*.jsx" -o -name "*.py" -o -name "*.php" -o -name "*.java" -o -name "*.go" \) -not -path "./node_modules/*" -not -path "./.git/*" -not -path "./dist/*" -not -path "./build/*" -not -path "./.next/*" -not -path "./venv/*" -not -path "./.venv/*" -exec wc -l {} + 2>/dev/null | awk '$1>500 && $2!="total"{print "  "$1" lines: "$2}' | sort -rn | head -10
if [ -f package.json ] && command -v python3 >/dev/null; then python3 - <<'PYEOF'
import json
try:
    d=json.load(open('package.json')); n=len(d.get('dependencies',{})); m=len(d.get('devDependencies',{}))
    print(f"-- package.json deps: {n} runtime, {m} dev" + ("  WARN: >40 runtime deps — audit/remove unused (npx depcheck)" if n>40 else ""))
except Exception as e: pass
PYEOF
fi
[ -f requirements.txt ] && echo "-- requirements.txt lines: $(grep -cvE '^\s*(#|$)' requirements.txt)"
echo "-- commented-out code / TODO-FIXME-HACK counts"; echo "  TODO/FIXME/HACK: $(grep -rInE "TODO|FIXME|HACK|XXX" "${EX[@]}" . 2>/dev/null | wc -l)"; echo "  commented code lines (heuristic): $(grep -rInE "^[[:space:]]*(//|#)[[:space:]]*(const|let|var|def|function|return|if|for|import|await)[[:space:](]" "${EX[@]}" . 2>/dev/null | wc -l)"
LIMIT=10 g "console\.log\(|print\(|debugger;" --include=*.js --include=*.ts --include=*.tsx --include=*.py | head -10

sec "DEPENDENCY AUDIT"
if [ -f package.json ] && command -v npm >/dev/null; then npm audit --omit=dev 2>/dev/null | tail -15; fi
if [ -f requirements.txt ]; then if command -v pip-audit >/dev/null; then pip-audit -r requirements.txt 2>/dev/null | tail -15; else echo "tip: pip install pip-audit"; fi; fi
if command -v osv-scanner >/dev/null; then osv-scanner -r . 2>/dev/null | tail -15; fi
if command -v gitleaks >/dev/null; then echo "-- gitleaks (incl. history)"; gitleaks detect --no-banner -q 2>&1 | tail -15; else echo "tip: install gitleaks to scan git history"; fi
command -v semgrep >/dev/null && echo "tip: run 'semgrep --config auto .' for deeper SAST" || echo "tip: pip install semgrep"

sec "SUMMARY"
if [ $HIGH -eq 1 ]; then echo "HIGH-signal secret pattern found: rotate/revoke first, then clean history."; exit 1; fi
echo "No high-signal secrets. Review leads manually; a clean scan is not proof of safety."
