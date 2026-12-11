# Load Time Wiring Probe

## Probe the wiring before you trust the tests

- List every element id the script reads and confirm each id exists in the page markup.

- Confirm each helper function is defined before the code that calls it on first load.

- Check form fields for names that shadow form properties such as name and id.

- Confirm event handlers attach after the elements exist in the document.

- Treat a passing simulation as a claim about logic only and never as proof the page loads.

## Load the page in a real browser

- Open the built page with `browser.browse` and confirm the first screen renders without a console crash.

- Click the primary button and confirm the expected result appears.

- Exercise the main flow end to end when the page has more than one step.

- Record the exact page and the action that proved the wiring works.

## Report the probe result honestly

- Report a build as passing only when the wiring probe and the real browser load both pass.

- Report a static only check as NEEDS-FIX when no real browser load ran.

- Name the missing browser check and the files that still need it in the same turn.

- Fix a load crash and rerun the probe before you announce the build again.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Run the wiring probe on each changed file right after you edit it so a crash surfaces before a full sweep.

- Keep a short list of the ids and buttons each page must wire so the probe has a fixed target.
