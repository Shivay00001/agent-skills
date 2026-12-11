# Stack-Specific Pitfalls & Fixes

## Node.js / Express / NestJS
- `helmet`, `express-rate-limit`, `cors({origin: allowList, credentials:true})`, body size limits (`express.json({limit:'100kb'})`), `trust proxy` configured correctly (rate-limit by real IP), disable `x-powered-by`.
- Validate with zod/joi/class-validator (`whitelist:true, forbidNonWhitelisted:true`).
- Avoid `child_process.exec` with input; `execFile` + args array. No `eval`, `new Function`, `vm` for untrusted code (use isolated-vm/containers).
- Prototype pollution: avoid deep-merge of user input; patched lodash/qs; `Object.create(null)`.
- Mongo: sanitize operators; `strictQuery`; no `$where`.
- JWT: `jsonwebtoken` verify with `algorithms`; bcrypt/argon2; `cookie-session`/`express-session` with `secure`, `httpOnly`, `sameSite`, strong secret, store (Redis) not MemoryStore.
- ReDoS-prone regexes; `path.join` + `resolve` prefix check; `multer` limits + file filter; `npm audit`, `--ignore-scripts` for installs where possible.
- Don't `res.send(err.stack)`; set `NODE_ENV=production`.

## Next.js / React / Vue / Angular
- Everything in `NEXT_PUBLIC_*`/`VITE_*`/`REACT_APP_*` is public → no secrets. Server secrets only in server code/route handlers.
- **React2Shell (CVE-2025-55182 / Next CVE-2025-66478)**: unauthenticated RCE in RSC server-function handling; patch React + Next.js immediately, rebuild/redeploy, rotate env secrets if a vulnerable build was public (`2025-2026-updates.md`).
- Auth checks in **every** Route Handler / Server Action / `getServerSideProps` (middleware-only auth has had bypasses e.g. CVE-2025-29927 `x-middleware-subrequest` → patch & also check in handlers; strip internal headers at edge).
- Server Actions = public POST endpoints: validate input + authz + CSRF (origin check) each time; don't pass sensitive data via client props; `server-only` package.
- `dangerouslySetInnerHTML`/`v-html`/`[innerHTML]`/`bypassSecurityTrust*` only with DOMPurify; sanitize markdown (rehype-sanitize); avoid `href={userUrl}` w/o scheme check; image optimizer `remotePatterns` allow-list (SSRF); disable source maps public; CSP with nonces (`middleware`); keep Next/React patched (RSC deserialization/RCE class of bugs—update promptly).
- Don't leak data in `__NEXT_DATA__`/RSC payload (props include whole objects → return only needed fields).
- Open redirects in `redirect(searchParams.next)`; validate. CORS in API routes explicit.

## Python — Django / Flask / FastAPI
- Django: `DEBUG=False`, `ALLOWED_HOSTS`, `SECRET_KEY` from env, `SECURE_*` settings (`SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, HSTS), CSRF middleware on, ORM not `raw()/extra()` with f-strings, `mark_safe` sparingly, DRF serializers `fields=[…]` explicit (never `__all__` with sensitive), permission classes default `IsAuthenticated`, throttle classes, `python manage.py check --deploy`.
- Flask: `SECRET_KEY` strong, Jinja autoescape on (no `|safe`/`Markup` on user data), no `render_template_string` with input (SSTI), `debug=False` (Werkzeug debugger = RCE), Flask-Talisman, Flask-Limiter, `send_from_directory` for files.
- FastAPI: Pydantic models for all inputs (`extra='forbid'`), response_model to filter fields, Depends() auth on routers, disable `/docs` in prod or protect, CORS allow-list, no `eval`, parameterized SQLAlchemy.
- Generic Python: `yaml.safe_load`, no `pickle` on untrusted, `subprocess` w/o `shell=True`, `defusedxml`, `secrets` module, `requests` with `timeout` + `verify=True`, Bandit + pip-audit.

## PHP / Laravel / WordPress
- PHP: `display_errors=Off`, `allow_url_include=Off`, `expose_php=Off`, disable dangerous functions (`exec, system, passthru, shell_exec, eval` as policy), PDO prepared statements, `password_hash`, `htmlspecialchars` ENT_QUOTES, no `unserialize` on input, strict `include` allow-list, `open_basedir`, uploads outside webroot.
- Laravel: `APP_DEBUG=false` (debug page RCE history), `APP_KEY` secret & rotated, `$fillable` not `$guarded=[]`, Eloquent bindings (no `DB::raw` with input), Blade `{{ }}` not `{!! !!}`, policies/gates, throttle middleware, `.env` not web-accessible, `php artisan config:cache`.
- WordPress: auto-update core/plugins/themes, remove unused plugins/themes, no nulled/pirated themes (malware), 2FA admins, rename/limit `xmlrpc.php` & REST user enumeration, disable file editor (`DISALLOW_FILE_EDIT`), unique salts, DB prefix irrelevant but least-priv DB user, WAF (Wordfence/Cloudflare), secure `wp-config.php` perms, block `wp-content/uploads/*.php`, backups, hide `readme.html`/version.

## Java / Spring / .NET
- Spring: Actuator endpoints locked (`management.endpoints.web.exposure.include=health`), Spring Security default-deny, CSRF on for browser apps, parameter binding `@InitBinder` allow-list/DTOs (mass assignment/Spring4Shell class), no SpEL on input, patch Log4j/Spring/Jackson/Struts, safe deserialization filters (`ObjectInputFilter`), `H2 console` off, secrets from vault.
- .NET: `[Authorize]` default policy, anti-forgery tokens, EF parameterization, no `BinaryFormatter`, `System.Text.Json` w/o type handling, request validation, data-protection keys persisted & protected, disable `Swagger` public, HSTS.

## Supabase / Firebase / BaaS
- **Supabase**: RLS **enabled on every table** in exposed schemas + explicit policies; `anon` key is public (safe only with RLS); `service_role` key **never** client-side; no `security definer` functions without `search_path` + checks; views bypass RLS unless `security_invoker`; Storage buckets private + policies; Edge Functions verify JWT; disable unused auth providers/sign-ups; restrict `public` schema exposure; test policies as `anon` and as user B.
- **Firebase**: Firestore/RTDB/Storage rules never `allow read, write: if true` or `if request.auth != null` alone (any signed-in user = all data) → ownership/role checks; validate fields in rules (no client-set `role/isAdmin`); App Check; restrict API keys; Cloud Functions authz (callable `context.auth`); don't ship service-account JSON; separate dev/prod projects; anonymous auth abuse limits.
- **Appwrite/PocketBase/Hasura**: collection/permission rules per role, admin UI private, Hasura admin secret never in client, disable introspection/console in prod, role-based row filters.

## Netlify / Vercel / Cloudflare Pages / static hosting
- Env vars: public vs server-only; don't expose build-time secrets in client bundle; Netlify Functions/Vercel API routes need own authN/authZ & CORS & rate limits (they're public endpoints); set security headers (`_headers`, `vercel.json`); deploy previews can leak (protect with password/SSO; preview envs shouldn't use prod secrets/DB); disable `/.git` upload; remove source maps; custom-domain DNS hygiene (takeover); form spam protection (honeypot/reCAPTCHA); identity/redirect rules don't create open redirects; rotate deploy hooks/build tokens; restrict team permissions + 2FA.
- Demo/landing sites (e.g., lead forms): validate & rate-limit form handlers, don't embed CRM/API keys in client JS, sanitize before storing, escape in admin views (stored XSS in dashboards).

## Razorpay / Stripe / UPI integrations
- Create order server-side with computed amount; verify `razorpay_signature` (HMAC of `order_id|payment_id` with key secret) on server; webhook signature on raw body; key secret server-only; capture/refund via server; idempotency; reconcile via settlement reports; restrict dashboard roles + 2FA; test mode keys separate; never log full payloads with card/UPI details.

## WhatsApp / Telegram / Slack / Email bots & automation (n8n, Zapier, Make)
- Verify webhook signatures/tokens (`X-Hub-Signature-256` for Meta); rate-limit; treat message content as untrusted (prompt/command injection); restrict who can trigger commands (allow-list user IDs); secrets in credential stores; n8n/Node-RED/Make instances behind auth (exposed n8n/Node-RED = RCE), disable public webhooks you don't need, update frequently, encrypt credentials (N8N_ENCRYPTION_KEY set & backed up).

## Python/Node scrapers, automation tools & desktop apps (Electron/Tauri)
- Electron: `contextIsolation:true`, `nodeIntegration:false`, `sandbox:true`, validate IPC, CSP, no `shell.openExternal` with untrusted URLs, no remote content in privileged windows, signed auto-updates, `webSecurity` on.
- Automation scripts: no creds in scripts/git, least-priv tokens, input from web is untrusted (injection into DB/commands), respect rate limits/ToS.
