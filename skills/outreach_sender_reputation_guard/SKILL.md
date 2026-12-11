# Outreach Sender Reputation Guard

## Check the batch file and approval before the first send

- Verify the dated batch file for today exists before you announce sending or start the first send, and confirm its date matches today and its row count matches the batch you plan to send.

- Stop at the preflight failure when the file for today is missing or dated yesterday, and do not start sending from yesterday file.

- Confirm the approval card is tapped and no longer pending before the first send, and wait for the tap instead of starting a send that will time out while approval is pending.

- Treat a send that times out while approval is still pending as not sent, because the send was never dispatched, and check the Sent mailbox before any later attempt.

- Treat an equivalent write already running as an in-flight lock, not as throttling or a failed send, and do not retry while the lock is present.

- Wait for the lock to clear and check the Sent mailbox first, and resume only from the first unsent row in a later run after the lock clears.

## Classify every send outcome

- Sort each provider response into exactly one bucket before you record it. A hard failure means the address is dead, such as an unknown mailbox or a nonexistent domain. Throttling means the provider is limiting you, such as a rate limit, quota exceeded or try again later. A reputation signal means the sender is under threat, such as a spam rejection, block or complaint.

- Record the raw response text beside the classification so a later review can check your call. Never record a bare count without the response that produced it.

- Treat a client side timeout as an unknown outcome, never as a provider response to classify, because the send may have completed server side while the response was lost.

- Catch the timeout per send so one lost response does not abort the whole batch script, record that row as pending, and check the Sent mailbox for it before any retry.

- Never retry a timed out send blind, because a retry after a silent success sends a duplicate.

## Back off on throttling, never invalidate

- Keep throttled addresses in the queue for a later run. A rate limit says nothing about the address, so never mark the lead invalid or count it as a bounce.

- Stop adding new sends once throttling appears across several consecutive sends, and let the window reset. Resume at a slower pace rather than pushing through to finish the batch.

- Report throttles as their own count in the batch summary. Rolling them into the bounce count corrupts the lead pipeline and hides the real problem.

## Stop on a spam signal

- Halt the run the moment a spam rejection or block arrives. One spam verdict outranks finishing the batch.

- Investigate before any further send: check the content, the address list and the account health. Tell the user what you found and wait for their word before resuming.

## Respect the warmup ramp

- Keep the daily volume inside the warmup ramp for the sending account. A new or cold sender starts small and grows gradually, and jumping to full volume burns the domain.

- Run the Sent-check before each send so a timed-out call never becomes a duplicate. Mark timed-out sends as pending and verify them in the Sent mailbox before any retry, never inside the same run.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for sending and for reading the Sent mailbox when you verify uncertain sends.

- [AgentMail](~/workspace/custom-connectors/custom.legacy-agentmail/CONNECTOR.md) for the dedicated sending route and its provider responses.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Verify addresses before the batch so provider responses carry signal instead of list noise. Verification up front is what keeps a throttle from looking like a bad list.

- Warm a new sender on engaged, consented traffic first so cold batches never carry the reputation risk alone.
