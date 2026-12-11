# Mobile (Android / iOS / React Native / Flutter) — OWASP MASVS & Mobile Top 10

## Rules
- **Anything shipped in the app is public**: hardcoded API keys, secrets, admin endpoints, feature flags, signing keys, Firebase service accounts. Move secrets to backend; restrict public keys (package name + SHA-1, bundle ID, API restrictions).
- Backend must enforce all authz — never trust the app (modified/rooted/Frida clients).

## Issues → Prevention
- **Insecure data storage** (SharedPreferences/plist/SQLite/logs/clipboard/backups/screenshots/keyboard cache) → Android Keystore/EncryptedSharedPreferences/SQLCipher; iOS Keychain with `kSecAttrAccessibleWhenUnlockedThisDeviceOnly` + Data Protection; `allowBackup=false`/exclude sensitive; no tokens/PII in logs (`Log.d`/NSLog); `FLAG_SECURE` on sensitive screens; clear clipboard; no sensitive data in notifications.
- **Insecure communication** → TLS only; no cleartext (`usesCleartextTraffic=false`, ATS on); certificate pinning (backup pin, rotation plan) via Network Security Config/TrustKit/OkHttp pinning; no custom TrustManager that accepts all; detect proxy optionally.
- **Insecure authentication/authorization** → server-side checks; biometric via Keystore-bound keys (`setUserAuthenticationRequired`), not just a boolean callback; short-lived tokens; refresh rotation; secure logout wipes tokens; no local-only PIN checks.
- **Weak crypto** → platform crypto APIs, AES-GCM, no hardcoded keys/IVs, CSPRNG.
- **Insecure/exported components (Android)** → `exported="false"` by default on Activities/Services/Receivers/Providers; permission-protect; validate Intent extras; `PendingIntent` `FLAG_IMMUTABLE`; avoid implicit intents for sensitive data; ContentProvider path traversal/SQLi → parameterize + no `grantUriPermissions` broadness.
- **Deep links / URL schemes / App Links hijack** → Android App Links / iOS Universal Links with domain verification; validate & authorize every param; never perform sensitive actions from a link w/o confirmation; don't pass tokens in link params; prevent OAuth redirect interception (PKCE, claimed HTTPS redirect).
- **WebView risks** → disable JS unless needed; `setAllowFileAccess(false)`, `setAllowUniversalAccessFromFileURLs(false)`; remove `addJavascriptInterface` or restrict with `@JavascriptInterface` + origin allow-list; only load HTTPS allow-listed URLs; safe browsing; no sensitive data in URL; `WKWebView` over `UIWebView`; validate `postMessage`/bridge calls.
- **Binary protections / reverse engineering** → R8/ProGuard obfuscation, strip symbols, anti-tamper/integrity (Play Integrity / App Attest / DeviceCheck), root/jailbreak/emulator/debugger/hook detection as **defense-in-depth** (never the only control), disable debuggable, no `android:debuggable`, release signing keys protected (Play App Signing).
- **Code quality / injection** (SQLi in local DB, format string, memory bugs in native code) → parameterized queries, safe languages, update NDK libs, SAST (MobSF).
- **Third-party SDKs** → vet permissions/data collection, pin versions, privacy manifests, minimize SDK count, network egress review.
- **Excessive permissions / privacy** → least permissions, runtime prompts with purpose, data-safety/privacy labels accurate, no unnecessary contacts/SMS/location, DPDP/GDPR consent.
- **Insecure updates / dynamic code loading (CodePush, DexClassLoader)** → signed updates only, no remote code from untrusted source.
- **Tapjacking/overlay** → `filterTouchesWhenObscured`, secure UI for sensitive actions.
- **Backup/restore & multi-user/device-transfer leaks**, **screenshot/screen recording**, **app-switcher snapshots** → blur/hide sensitive views on background.
- **Push notification & FCM/APNs** → no sensitive payloads; server keys secret; validate topic subscriptions.
- **React Native/Flutter/Cordova** → secrets not in JS bundle; Hermes bytecode isn't encryption; secure storage plugins; disable debug menus/dev server in release; validate OTA update signing.
- **Firebase mobile backends** → Firestore/RTDB/Storage rules locked (no `if true`), App Check enabled, API key restrictions, no open signup abuse (`admin` flags settable by client).

## Testing
MobSF static+dynamic, Frida/objection on **your own** build, Burp/mitmproxy with pinning checks, `apkleaks`/trufflehog on APK/IPA, MASTG test cases, check `AndroidManifest.xml` & `Info.plist` review, Play/App Store pre-launch reports.
