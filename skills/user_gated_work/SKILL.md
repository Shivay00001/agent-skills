# Handle user-gated work without looping

## Probe every gate before you start work

- List every route, session and credential step the run touches before you create or upload anything.

- Probe each route with the cheapest read that proves the session is alive, such as loading the account page or calling a whoami endpoint.

- Record each route as valid or expired before you do any work, and treat a route you cannot probe as expired.

- Prefer a browser session the user already holds over asking for any credential, and never discover an expired session halfway through a run.

## Do the valid work and bank the rest

- Publish normally to every route whose session is valid, and open the live link to confirm each publish before you report it.

- Save the finished piece as a dated draft in the goal workspace for every route whose session expired, naming the file with the date and the route and the piece title.

- Mark the run outcome as degraded rather than failed whenever at least one route published or at least one draft was banked.

- Report a session block as the reason in the same turn, and never report a blocked route as published.

## Ask once and batch every user step

- Collect every expired session and every user step into one batched request that names each account and the exact step the user must do.

- Send that request once, and on the next run bank drafts again and note that the earlier request is still open instead of presenting the same missing login as new information.

- Hand over one crisp request per track when the user must complete a step you cannot, naming exactly what to do, and then wait without dribbling further asks.

- Request a time-bound code only when the approver can act inside its expiry window, and warn the approver of the expiry length before you request the code.

- Do not request a second code while the first code is still live, and if a code expires, confirm the approver is ready before you request a fresh one.

## Route secrets safely and cap retries

- Never ask for a live secret in chat, and point the user at the Secure Vault or at direct browser entry instead, naming the exact step you need from them.

- Decline an offered card number or CVV and name the safe route, and never repeat a secret the user pasted into chat.

- Keep credentials out of files, logs, scripts and skills, and store a value that must persist in the Secure Vault only.

- Before you send a Secure Vault card for a credential, read the exact slot name the pipeline reads and name that exact slot in the request.

- After the user pastes into that slot, run the live check that returns the account identity and confirm it matches the expected account before you claim the credential is connected.

- Try a credential step at most twice, then stop and switch to a different route or to the manual path or report the blocker and wait.

- Never loop the same failure a third time, and treat a code expiry caused by a late approval as a readiness problem rather than a reason to request codes in parallel.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer a long-lived API token or app password over a browser session wherever the route offers one, so the run never depends on cookies.

- Prefer the user's own tap for anything that touches money, since their tap is both the authorization and the audit trail.
