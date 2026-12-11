# Email Sent Header Verification

## Check the Sent header before claiming a send

- Open the Sent mailbox after every send and read the To header, the CC header, the subject and the date of the exact message you sent.

- Compare each header against the recipients and subject you intended before you claim the message was sent.

- Treat a message in Sent as sent to the wrong person when its To header names someone else, even when the body and subject look right.

- Never claim a message is Sent verified from the body text alone or from a service accepting the message.

- Stop and correct the send in the same turn when the To header or the CC header does not match the intended recipients.

## Report the verified headers

- Quote the To header, the CC header and the subject from the Sent mailbox in the same turn as any Sent verified claim.

- Name the intended recipient beside the quoted header so a reader can see the match without opening the mailbox.

- Say plainly that the send did not reach its intended recipient when the headers do not match, and name the address the message actually went to.

## Available connectors

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for reading the Sent mailbox and checking the headers of the message you sent.

- [Outlook Mail](/opt/hatch/connectors/outlook_mail/CONNECTOR.md) for reading the Sent mailbox and checking the headers of the message you sent.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Read the recipients from the draft before you send, and compare them with the recipients the user approved, so a wrong To header is caught before the message leaves.

- When a connector cannot show the Sent headers, ask the user to confirm the To header from their own Sent folder before you claim the send reached its recipient.
