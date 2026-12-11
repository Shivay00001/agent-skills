# Session-gated scheduled publishing

## Probe every session before you publish anything

- List every publish route this run touches, such as Dev.to, Hashnode, Archive.org, a YouTube channel, or X.

- Probe each route with the cheapest read that proves the session is alive, such as loading the account page or calling a whoami endpoint.

- Record each route as valid or expired before you create or upload anything. Never discover an expired session halfway through a publish.

- Treat a route you cannot probe as expired, never as valid.

## Publish where valid, bank drafts where expired

- Publish normally to every route whose session is valid, and open the live link to confirm each publish before you report it.

- Save the finished piece as a dated draft in the goal workspace for every route whose session expired, ready to post with one command and no rework.

- Name each draft file with the date, the route, and the piece title so a later run can pick it up without asking anyone anything.

- Mark the run outcome as degraded rather than failed whenever at least one route published or at least one draft was banked.

## Ask for logins once, then stop asking

- Collect every expired session into one batched request that names each account and the exact login step the user must do.

- Send that request once. When the sessions are still expired on the next run, bank drafts again and note that the earlier request is still open. Never present the same missing login as new information two days in a row.

- Keep the batched request short enough to act on in one sitting.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer a long-lived API token or app password over a browser session wherever the route offers one, so the run never depends on cookies.

- Say so plainly in the report when a piece must go out on a fixed date and its session is still expired, instead of quietly skipping the route.
