# Production Auth & Identity

## What this covers

Authentication, authorization, and identity for a production system: who a caller is, what they may do, how sessions and secrets live and die. Every rule below maps to one item from the Software Engineering Fundamentals list (Hussam Qamar, @hussam.qamar, 10 Nov 2026) or to one of the 20 vibe-coded login mistakes (Instagram screenshot, "Aur 10,000 users ka data leak / Vibe coded login ki 20 galtiyan", 23 Nov 2026). The fix line from that list stands: don't hand-roll auth — use a library.

## The checklist

- Require authentication on every route that serves user-specific data; never ship an endpoint that trusts a caller without verifying identity.
- Enforce every login and permission check on the server on every request; never rely on a frontend-only check — the client is untrusted input.
- Enforce authorization on every authenticated action, including every admin route and admin action, on the server; never hide an admin page in the UI and call it protected.
- Store secrets only in a managed secret store or the Secure Vault; never commit a secret, token, or private key to a repo, log, or chat message.
- Read configuration from environment variables; never hard-code credentials, endpoints, or keys in source.
- Sign JWTs with a long, random secret from the secret store; never ship a default, weak, or published signing secret such as "secret".
- Remove every default credential before launch and force a credential change on first setup; never leave a default admin / admin123 (or equivalent) account live.
- Give every session a server-side record with an expiry; never treat a client-held value as proof of a session on its own.
- Verify every JWT on every request — signature, expiry, audience, issuer; never accept a token that was only decoded and never verified.
- Never store a token in localStorage or any JavaScript-readable store; keep tokens in HttpOnly cookies so XSS cannot steal them.
- Give every token an expiration and a refresh path that rotates the refresh token on each use and detects reuse; never issue a token that lives forever or a refresh token that never rotates.
- Make logout kill the session server-side and revoke the refresh token; never leave a session usable after the user logged out.
- Set HttpOnly, Secure, and SameSite flags on every cookie; never ship a session cookie without them.
- Never return an OTP, reset code, or any secret in an API response; verification codes travel only through the out-of-band channel (SMS/email) to the registered contact.
- Give every OTP a short expiry (minutes) and single use; never let an OTP live forever or be tried indefinitely.
- Lock an account after repeated failed sign-ins and require a verified recovery step; never let password guessing run unbounded with no lockout.
- Rate-limit and slow down brute-force attempts per account and per IP, with backoff, and cap verification attempts per OTP code to a small number; never answer a flood of guesses at full speed.
- Build password reset flows with single-use, expiring tokens sent only to the registered address, invalidated after first use; never let a reset link work twice.
- Never reveal whether an account exists — use one generic message for login, reset, and signup errors; never answer "Email not found" or its equivalent.
- Generate reset and verification tokens with a cryptographic random source and enough entropy to be unguessable; never derive a token from a timestamp, user id, or short numeric sequence.
- Require password re-authentication and verification of the new address before changing an account's email; never change an email on a bare request.
- Invalidate all existing sessions and tokens when a password is reset; never leave old sessions alive after reset.
- Treat magic links like passwords: single-use, short-lived, and bound to the requesting session; never let a magic link be replayed.
- Verify the OAuth `state` value (and PKCE where supported) on every callback; never accept an OAuth callback whose state was not checked.
- Offer two-factor authentication on every account that holds real data, and make it mandatory for admin accounts; never leave an admin account without 2FA.
- Support passkeys where the platform allows them; never force passwords as the only sign-in path when a phishing-resistant option exists.
- Support single sign-on (SSO) for team and enterprise accounts; never build a parallel password store when the identity provider already answers the question.
- Enforce role-based access control with explicit roles and permissions, resolved server-side from the authenticated session; never trust a role or `isAdmin` flag sent by the client, and never gate access with ad-hoc `if user.is_admin` checks scattered through handlers.
- Enforce row-level security where one database holds many tenants or users; never rely on application code alone to keep rows apart.
- Issue API keys per client with a recorded owner and scope; never share one key across clients or ship a key with no way to revoke it.

## Apply the standing bar

- Hold this skill to the production bar: zero tolerance for vulnerabilities, rate-limit violations, unhandled errors, broken URLs, or guessed data.
- A system that fails any rule above is NEEDS-FIX, never counted live, no matter how complete the rest of the build looks.
- Verify by running the flow, not by reading the code: sign in, expire a token, revoke a key, lock an account, and confirm each behaves as the rule requires.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a live check is blocked, report the blocked step and the exact evidence you do have instead of upgrading an unknown into a passing claim.
