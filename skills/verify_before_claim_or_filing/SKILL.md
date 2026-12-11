# Verify Before Claim or Filing

## Check existence before a negative claim

- Stop before claiming that a domain, service, API, app, or endpoint does not exist or is dead.

- Run a live check of the exact identifier first by resolving it, fetching it, or opening the exact URL with `browser.open`.

- Quote the tool, the exact target, and the result in the same turn as the claim.

- Report one of three distinct outcomes, namely exists and reachable, exists but not reachable from here, or not found after a live check.

- Never collapse bot protection, a region block, or a timeout into a claim that something does not exist.

- If you cannot run the check, say exactly that and do not assert non-existence by default.

- Record the check that backed any negative claim before letting it drive downstream work such as dropping a provider, closing a lead, or telling the user to give up.

- Stop before claiming a dated opportunity, grant, hackathon, application window, or filing has lapsed, closed, expired, or ended.

- Open the official page for the current edition and read its status and deadline in the page's own words before you claim a lapse.

- Quote the official page, the check date, and the status in the same turn as the lapse claim.

- Report open, closed, or cannot check as three distinct outcomes for a dated opportunity.

- Never treat passed date arithmetic, a worker summary, or an aggregator roundup as proof that an opportunity is closed.

- If you cannot check the official page, say exactly that and keep the item marked unverified instead of dropping it from the action list.

- Record the check before you let a lapse claim remove the item from a tap list or tell the user to give up on it.

## Re-read the full source before an absence claim

- Stop before claiming that a list, message, or document is empty or contains no item.

- Open the full source and read it to the end before making the claim, and never infer emptiness from a partial view or a truncated read.

- Quote the span you read and the item count you found in the same turn as the claim.

- If the source was cut off in your view, say that the read is incomplete and re-read it before reporting any absence.

- If the user corrects an absence claim, re-read the full source with the same method and walk the claim back in the same turn.

## Check identity fields before filing

- Stop before attaching, uploading, or submitting any identity-bearing document on the user's behalf.

- Open the document itself and read its identity fields, namely full name, role, email, phone, and employment and education history.

- Compare those fields against the user's known identity in memory and standing files, and never treat the filename as identity evidence.

- If any core field belongs to someone else, stop the filing immediately, quarantine the file, and flag it to the user in the same turn with the file path and the conflicting field quoted.

- After sourcing or rebuilding the correct document, repeat the identity check before resuming any filing.

- Apply the check to every new document the first time it is used on a filing surface and after any rebuild.

## Walk back a wrong claim fast

- Reopen or re-check the exact source in the same turn when the user says a claim looks wrong.

- Admit the miss plainly and fix the claim, the filing, or the downstream decision before repeating it.

- Record the recheck so a later turn does not repeat the bad claim.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a live check is blocked, report the blocked step and the exact evidence you do have instead of upgrading an unknown into a negative claim or a filing.
