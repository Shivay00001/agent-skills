# Vulnerable vs Fixed Patterns

## Contents
1. IDOR  2. Mass assignment  3. SQL injection  4. XSS  5. SSRF  6. JWT/session  7. File upload  8. Webhook signature  9. Rate limiting  10. LLM/agent  11. Supabase/Firebase rules

## 1. IDOR / BOLA
```js
// ❌ any logged-in user can read any invoice
app.get('/invoices/:id', auth, async (req,res)=> res.json(await Invoice.findById(req.params.id)));
// ✅ scoped to owner (404, not 403, to avoid existence leak)
app.get('/invoices/:id', auth, async (req,res)=>{
  const inv = await Invoice.findOne({ _id:req.params.id, userId:req.user.id });
  if(!inv) return res.sendStatus(404);
  res.json(inv);
});
```
Test: log in as user A, request user B's resource ID → must be 404/403. Apply to read, update, delete, export, and nested routes.

## 2. Mass assignment
```js
// ❌ user sets {"role":"admin"}
await User.update(req.body)
// ✅ allow-list
const {name, phone} = schema.parse(req.body);   // zod strict()
await User.update({name, phone})
```

## 3. SQL injection
```python
# ❌
cur.execute(f"SELECT * FROM users WHERE email='{email}'")
# ✅
cur.execute("SELECT * FROM users WHERE email=%s", (email,))
```
NoSQL: reject objects where strings expected (`{"$ne":null}`); cast/validate types.

## 4. XSS
```jsx
// ❌ <div dangerouslySetInnerHTML={{__html: userBio}} />
// ✅ render as text, or sanitize
import DOMPurify from 'dompurify';
<div dangerouslySetInnerHTML={{__html: DOMPurify.sanitize(userBio)}} />
```
Also: never put user data in `href="javascript:"`; validate URL schemes to http/https; set CSP.

## 5. SSRF
```python
import ipaddress, socket, urllib.parse
def safe_url(u, allow_hosts):
    p = urllib.parse.urlparse(u)
    if p.scheme not in ("http","https") or p.hostname not in allow_hosts: raise ValueError
    for ai in socket.getaddrinfo(p.hostname, None):
        ip = ipaddress.ip_address(ai[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved: raise ValueError
    return u
# then requests.get(u, allow_redirects=False, timeout=5)
```
Cloud: enforce IMDSv2, block 169.254.169.254 at network layer.

## 6. JWT / session
- Verify with pinned algorithm: `jwt.verify(t, key, {algorithms:['HS256'], issuer, audience})`.
- Access token 5–15 min, refresh token rotating + stored hashed; revoke on password change/logout.
- Password reset: single-use, ≥128-bit random token, 15-min expiry, same response whether email exists or not.
- OTP: 6 digits max 5 attempts, per-account + per-IP limit, expire in 5 min.

## 7. File upload
```js
const ALLOWED = new Set(['image/png','image/jpeg','application/pdf']);
// check magic bytes (file-type lib), not just extension/Content-Type
// name = crypto.randomUUID()+ext; store in private bucket; serve via signed URL
// limit size (e.g. 5MB); strip EXIF; never serve uploads from same origin as app with inline HTML/SVG
```

## 8. Webhook signature (Razorpay/Stripe style)
```js
const expected = crypto.createHmac('sha256', SECRET).update(rawBody).digest('hex');
if(!crypto.timingSafeEqual(Buffer.from(expected), Buffer.from(sig))) return res.sendStatus(401);
// then: check event id not processed before (idempotency), verify amount/currency vs your DB order
```
Never mark an order paid from client redirect/callback params alone.

## 9. Rate limiting
Per-IP **and** per-account on: login, signup, OTP send/verify, password reset, search/export, coupon apply, any LLM call (cost abuse). Return 429 with `Retry-After`. Add CAPTCHA after N failures.

## 10. LLM / agent apps
- Prompt injection: assume retrieved docs/web/email/user text can contain instructions. Don't give the same agent both untrusted input and powerful tools without confirmation.
- Tools: least privilege, per-user scoped credentials, allow-listed commands/domains, human-in-the-loop for send/delete/pay/deploy.
- Never put API keys/system secrets in prompts or return them in tool output. Encode LLM output before rendering (it can emit HTML/markdown links/images that exfiltrate data).
- Cap tokens, tool-call loops, and spend per user.

## 11. Supabase / Firebase
- RLS enabled on **every** table; policies like `using (auth.uid() = user_id)`; test with anon key.
- `service_role` key only on server, never in client bundle.
- Firebase rules: no `allow read, write: if true`; storage buckets private by default.
