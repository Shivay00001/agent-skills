# Production AppSec

## What this covers

Application security for a production system: keeping hostile input out, keeping data inside its trust boundary, and keeping dependencies and defaults safe. Every rule below maps to one item from the Software Engineering Fundamentals list (Hussam Qamar, @hussam.qamar, 10 Nov 2026).

## The checklist

- Validate every input against an allowlist of shape, type, length, and range; never trust a value because it arrived in a familiar field.
- Sanitize output for its destination context before rendering or storing it; never pass raw user content into HTML, a query, or a shell.
- Re-validate data on the server even when the client already validated it; never treat client-side checks as security.
- Stop cross-site scripting (XSS) by escaping output, using a content security policy, and never injecting untrusted strings into a page.
- Stop cross-site request forgery (CSRF) with per-session tokens on every state-changing request; never let a form or API call change state on a cookie alone.
- Stop SQL injection with parameterized queries everywhere; never build a query by concatenating user input.
- Stop server-side request forgery (SSRF) by allowlisting outbound destinations and blocking private-network targets; never let user input choose a URL the server fetches.
- Stop open redirects by allowlisting redirect targets; never redirect to a URL taken from a request parameter.
- Stop path traversal by resolving paths inside an allowed root and rejecting `..` and absolute paths; never open a file named by user input.
- Stop command injection by calling fixed commands with argument arrays and never a shell; never interpolate user input into a shell string.
- Stop mass assignment by allowlisting the fields a request may set; never bind a whole request body onto a model.
- Stop clickjacking with `X-Frame-Options` or `frame-ancestors`; never let the app be framed by an arbitrary site.
- Ship a content security policy that names exactly which sources may load scripts, styles, and frames; never run with a policy of `*`.
- Ship security headers on every response, including strict transport security, a content-type guard, and a referrer policy; never leave headers to framework defaults.
- Serve everything over HTTPS and redirect HTTP to it; never serve a login, token, or form over plain HTTP.
- Scan dependencies for known vulnerabilities on every build and upgrade or pin around the finding; never ship a dependency with a known exploitable flaw.
- Apply the principle of least privilege to every service, key, and role: the minimum access that does the job, nothing more; never run a worker or job as an admin.
- Treat data privacy (GDPR) as a build constraint: collect the minimum, honor deletion and export requests, and record a lawful basis; never collect personal data with no purpose and no path to delete it.

## Apply the standing bar

- Hold this skill to the production bar: zero tolerance for vulnerabilities, rate-limit violations, unhandled errors, broken URLs, or guessed data.
- A system that fails any rule above is NEEDS-FIX, never counted live, no matter how complete the rest of the build looks.
- Verify by attacking the build, not by reading the code: send the malicious input, follow the redirect, frame the page, and confirm each is stopped.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a live check is blocked, report the blocked step and the exact evidence you do have instead of upgrading an unknown into a passing claim.
