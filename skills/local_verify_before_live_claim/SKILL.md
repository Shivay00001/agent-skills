# Verify Before Announcing Something Live

## Open the exact link first

- Open the exact public URL the platform returned before any live announcement. Use `browser.open` and confirm the expected content renders.

- Confirm the page shows the real content, not a placeholder, an error page, or an empty body. Treat a bare 200 status as insufficient proof.

- Hand over the same link you opened. Never rebuild the URL from memory or guess the slug.

## Exercise the core function

- Perform the tool's primary action end to end in the browser before calling it working. Submit the form, run the core flow, and confirm a real result appears.

- Check the backend wiring behind every live feature. Confirm API calls respond and connected services are configured, not just that buttons render.

- Treat passing tests alone as insufficient for a production-grade claim. Report the observed working behavior with the link in the same turn.

- If login, bot protection, or missing credentials block the action, say exactly that. Never announce the tool as live or working.

## Say what you actually saw

- State the link you opened and what rendered or worked there in the same turn as the announcement.

- If the item only exists in a dashboard, a private preview, or an upload receipt, say exactly that. Never call it live.

- If you could not complete the core action, report the blocked step instead of announcing success.

## Walk back a wrong claim fast

- Reopen the same link in the same turn when the user says it looks wrong, empty, or broken.

- Admit the miss plainly and fix the link, the deploy, or the wiring before announcing again.

- Record the recheck so a later turn does not repeat the bad claim.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a page sits behind login or bot protection, report visible only with a session instead of claiming it is live.

- Keep the opened link in the delivery message so the user can verify it in one tap.
