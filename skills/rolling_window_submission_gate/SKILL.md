# Gate submissions on a rolling window

## Record the actual completion time

- Record the exact time of every limited submission as soon as it completes, together with how many items were submitted and the window length the platform states.

- Compute the next eligible time from the last actual submission plus the window plus a small buffer, and never compute it from the scheduled run time.

- Keep that record where the next run can read it, so a late prior run moves the next window with it.

## Check the limit before you submit anything

- Read the portal limit message and the count submitted in the last window before the first new submission in a run.

- Treat a message that the team has started its limit in the last day as a hard stop, and submit nothing in that run.

- Check for an incomplete draft before you start a new batch, and finish or clear that draft first so it cannot duplicate a later submission.

## Report a limit block honestly and schedule the real retry

- Report the submitted count as zero when a run is blocked by a limit, and name the window and the last actual time and the next eligible time in the same report.

- Never report a limit-blocked run as a submission success, since a success status with zero submissions hides the missed batch.

- Schedule the retry after the next eligible time rather than at the previous fixed clock time, and keep the same gates for the retry, such as the draft check and the maximum count and stopping on a limit.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Verify whether a platform limit is rolling or calendar day before you assume either, since a calendar day assumption is what causes an early rolling window attempt.

- Add a buffer after the window clears when the platform rounds its window, rather than retrying at the exact minute the window should clear.
