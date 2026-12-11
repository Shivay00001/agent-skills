# Verify a Browser Download Reached Disk

## Confirm the file on disk

- Search the filesystem for the expected file name before you report any browser download as complete.

- Run the search with `muse.exec` and `find` across the working directory and the usual download locations, then read the result with `muse.read`.

- Treat a browser "downloaded" toast as a claim, not as proof, and announce the download only after you have seen the file on disk with its name and size.

## Prefer routes that leave a verifiable artifact

- Choose a repository sync, an API export, or a CLI download over a browser download button when the web app offers one.

- Check free disk space before a large export so a silent failure cannot masquerade as a finished download.

## Recover when the file is missing

- Retry the export once when the first attempt leaves no file on disk.

- Switch to a direct route, such as a repository sync or an API call that writes to `~/workspace`, when the retry also produces no file.

- Report the missing file and the route you switched to instead of repeating the same button.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for the expected file name and size before an export so the disk check has a target.

- Run exports from a shell or API call that writes directly to `~/workspace` when the browser cannot reach the download directory.
