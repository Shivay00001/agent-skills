# Verify Before Claiming Delivery

## Treat a confirmation as a claim, not proof

- Treat a browser toast, a render, a bare 200 status, or a service acceptance as a claim that delivery happened, not as proof of delivery.

- Check the delivery in its actual destination before you announce it, namely the live link for a publish or the filesystem for a download.

- Never announce a site, page, tool, deploy, publish, or download as live, working, or complete until the destination check passes.

## Open the exact link and exercise its core function

- Open the exact public URL the platform returned before any live announcement. Use `browser.open` and confirm the expected content renders.

- Confirm the page shows the real content, not a placeholder, an error page, or an empty body. Treat a bare 200 status as insufficient proof.

- Hand over the same link you opened. Never rebuild the URL from memory or guess the slug.

- Perform the tool's primary action end to end in the browser before calling it working. Submit the form, run the core flow, and confirm a real result appears.

- Check the backend wiring behind every live feature. Confirm API calls respond and connected services are configured, not just that buttons render.

- Treat passing tests alone as insufficient for a production-grade claim. Report the observed working behavior with the link in the same turn.

- If login, bot protection, or missing credentials block the action, say exactly that. Never announce the tool as live or working.

- If the item only exists in a dashboard, a private preview, or an upload receipt, say exactly that. Never call it live.

- If you could not complete the core action, report the blocked step instead of announcing success.

## Confirm a browser download reached disk

- Search the filesystem for the expected file name before you report any browser download as complete.

- Run the search with `muse.exec` and `find` across the working directory and the usual download locations, then read the result with `muse.read`.

- Announce the download only after you have seen the file on disk with its name and size.

- Choose a repository sync, an API export, or a CLI download over a browser download button when the web app offers one.

- Check free disk space before a large export so a silent failure cannot masquerade as a finished download.

- Retry the export once when the first attempt leaves no file on disk.

- Switch to a direct route, such as a repository sync or an API call that writes to `~/workspace`, when the retry also produces no file.

- Report the missing file and the route you switched to instead of repeating the same button.

## Say what you saw and walk back a wrong claim fast

- State the link you opened and what rendered or worked there in the same turn as the announcement.

- Quote the verified file path and size in the same turn as any download claim.

- Reopen the same link or re-check the same file in the same turn when the user says it looks wrong, empty, or broken.

- Admit the miss plainly and fix the link, the deploy, the wiring, or the export before announcing again.

- Record the recheck so a later turn does not repeat the bad claim.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a page sits behind login or bot protection, report visible only with a session instead of claiming it is live.

- Keep the opened link in the delivery message so the user can verify it in one tap.

- Ask the user for the expected file name and size before an export so the disk check has a target.

- Run exports from a shell or API call that writes directly to `~/workspace` when the browser cannot reach the download directory.
