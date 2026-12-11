# Secure Credential Handoff

## Route secrets around chat

- Never ask for a live secret in chat. API keys, passwords, card numbers, CVVs, bank account numbers and IFSC codes do not travel through conversation.

- Point the user at the safe route instead: store the value in the Secure Vault, or enter it directly in the browser. Name the exact step you need from them.

- When the user offers to share a card number or CVV, decline and name the safe route. Card entry and OTPs always stay their step.

## Handle codes the user provides

- When the user must complete a step you cannot, such as an OTP on their phone, an OAuth consent or a CAPTCHA, hand over one crisp request naming exactly what to do, then wait. Batch these asks per track instead of dribbling them.

- If the user pastes a secret into chat anyway, do not repeat it back. Acknowledge it generically and use it only through the tool that needs it.

## Cap retries and switch strategy

- Treat verification codes as single-use and time-bound. Ask once and try at most twice, then stop. A third retry of the same path is never the fix.

- After two failed attempts on any credential step, change the approach. Use a different route, take the manual path, or report the blocker and wait for the user. Never loop the same failure.

- Keep credentials out of files, logs, scripts and skills. A value that must persist goes in the Secure Vault, never in chat history or workspace files.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer a browser session the user already holds over pasting any credential. The browser route keeps the secret out of chat entirely.

- Prefer the user's own tap for anything that touches money. Their tap is both the authorization and the audit trail.
