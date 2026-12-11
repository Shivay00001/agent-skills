# Confirm Before Irreversible Action

## Snapshot the current state

- Before any delete, unpublish, remove or account-closure action, record the current inventory with exact identifiers in a file under `~/workspace`.

- Capture titles, platform IDs and URLs so you can audit exactly what changed afterward.

- Never skip the snapshot because the list looks small or the user sounds sure.

## Confirm the exact items

- Present the exact itemized list of what you will act on and get an explicit go on those items before you touch anything.

- Treat a vague instruction like "clean everything up" as a draft scope, and write back the narrowed list for approval.

- Act only on items the user approved by name, and stop the batch if any item is unclear.

## Prefer reversible fixes first

- Under compliance or probation pressure, default to reversible fixes first: edit the content, fix the issue, unlist, or move to draft.

- Reserve deletion for items the user explicitly approved for deletion by name.

- Say plainly which fix you chose and why when you present the plan.

## Stop and verify on correction

- When the user corrects the scope mid-action, halt the run immediately before anything else executes.

- Verify what already executed against your snapshot, then report the damage honestly with the exact item list.

- Wait for a fresh explicit confirmation before you resume or change course.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Stage the change on a draft or test account before you touch the production account.

- Run irreversible batches with a pause between batches so a correction can land before the next batch starts.