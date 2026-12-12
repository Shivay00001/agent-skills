---
name: baileys-whatsapp
description: Baileys (WhiskeySockets) unofficial WhatsApp Web multi-device library — QR/pairing-code connect, send/receive from code. Use for personal reply reading/handling only; NEVER bulk/cold spam. Ban risk on primary number.
---

# Baileys WhatsApp (unofficial)

Repo: WhiskeySockets/Baileys, MIT, TypeScript/JS, Node 20+.
Install: `npm i @whiskeysockets/baileys qrcode-terminal qrcode`
Docs: baileys.wiki. Package `@adiwajshing/baileys` is deprecated — never install.

## How it works
- Re-implements WhatsApp Web multi-device protocol over WebSocket (Noise + Signal). No browser/Selenium.
- Auth as linked companion device: QR scan (WhatsApp → Linked Devices → Link a Device) or pairing code.
- `makeWASocket({ auth: state })`, `useMultiFileAuthState('./auth_state')`, save creds on `creds.update`.
- Events: `connection.update` (qr / open / close + DisconnectReason), `messages.upsert` (incoming).
- Send: `sock.sendMessage(jid, { text })`. JID: `<number>@s.whatsapp.net`, groups `<id>@g.us`.
- Check number on WhatsApp: `sock.onWhatsApp(number)`.

## HARD RULES (VisionQuantech)
- UNOFFICIAL — not Meta/WhatsApp Business Cloud API. Automating a number can trigger bans; bulk/cold messaging violates WhatsApp ToS.
- Shivay's business number already carries ONE bulk-messaging flag. NEVER bulk, NEVER cold spam, NEVER automation-looking bursts from Baileys.
- Allowed: read incoming replies, one-by-one personal replies he approves, number-existence checks sparingly.
- Bulk/official route = WhatsApp Business Cloud API / Kapso. Baileys is not a substitute.
- Auth state folder = full account session. Keep local, 0700 dir / 0600 files, never commit, never share, never screenshot QR publicly (QR scan = account takeover). QR expires fast; regenerate per scan.
- Disconnect `loggedOut` = session dead, re-scan needed. Reconnect with backoff otherwise; respect rate limits, stop on any warning/restriction notice.
- Client work: never put client number on Baileys without written consent + ban-risk disclosure; official API for clients.

## Local setup (this workspace)
`~/workspace/baileys-wa/` — `node connect.js` prints QR in terminal + saves `qr.png`, logs incoming messages to `incoming.log`, NO auto-send. Scan is Shivay's tap only.
