# Reconcile batch counts before approval

## Reconcile every total against an independent source

- List every count you plan to present, then name the independent source for each one, such as a dashboard, a Sent mailbox, a file row count, or a platform widget.

- Compare the count from each source with the count from every other source before you present any total.

- Treat a mismatch as a blocker for that total, even when one source looks more plausible than the other.

- Recompute the total from the underlying rows or records when two sources disagree, instead of choosing the newer or larger figure.

- Present only the recomputed total when the sources agree after recomputation, and say which sources agreed.

## Name an unresolved gap instead of carrying it silently

- Report a discrepancy you cannot resolve with both figures, both sources, and the exact item it covers.

- Mark the affected total as unresolved and exclude it from any approval card, scoreboard, or cumulative total until it is resolved.

- Carry an unresolved discrepancy forward by name in the next run, so it is not rediscovered as a new surprise.

- Never let a new batch proceed on top of an unresolved total for the same pipeline without flagging that the baseline is uncertain.

## Keep batches and lanes separate

- Give each batch its own count, its own date, and its own sending lane, and never merge two cards or queues into one total.

- Dedup a new batch against every earlier batch in the same pipeline before counting it as fresh.

- Record reserved, held, and queued rows separately from sent rows, so a reservation in one batch never inflates or deflates another batch.

- Check a timed out or ambiguous send in its Sent record before counting it as sent, queued, or failed.

## Invalidate a card when batch state changes

- Run only one prep writer at a time for a pipeline, and queue a second prep run instead of letting it overwrite state while a card is pending.

- Record a version or checksum of the batch state beside the card counts, and re-read the batch state immediately before you present the card.

- Present only the counts from that final read, and name the state version or checksum in the card.

- Mark a presented card DEAD with DO NOT TAP in the same turn when a later prep run overwrites or replaces the batch state after the card was presented.

- Present the replacement card only from the new state, and name the old card as superseded so the user never taps the stale counts.

- Keep a held batch named separately from a fresh batch, and never merge them into one card or one total.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for reading the Sent mailbox when you verify a send count.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for one consolidated approval card only after its counts reconcile, so a single tap never falls on a mixed or miscounted batch.

- Reconcile counts at the start of a run, before building new batches, so a drift found late does not force a rebuild.
