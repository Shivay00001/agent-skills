# Production Delivery

## What this covers

Shipping to production safely and repeatedly: containers, pipelines, environments, releases, and the contracts between services. Every rule below maps to one item from the Software Engineering Fundamentals list (Hussam Qamar, @hussam.qamar, 10 Nov 2026).

## The checklist

- Containerize with Docker so the same image runs in dev, staging, and production; never ship from a machine whose state cannot be reproduced.
- Run CI/CD on every change: build, test, scan, and deploy through the pipeline; never deploy from a laptop by hand.
- Keep a staging environment that mirrors production data shape and configuration; never test a release for the first time in production.
- Manage infrastructure as code with versioned definitions and review; never change infrastructure by clicking in a console.
- Gate risky changes behind feature flags with a kill switch and an owner; never ship an irreversible change with no way to turn it off.
- Follow a branching strategy the whole team uses, with short-lived branches and review before merge; never commit directly to the main branch.
- Version releases with semantic versioning and keep a changelog; never ship a breaking change under a patch version.
- Design webhooks with signatures, retries, and idempotency, and verify the signature on receipt; never trust an incoming webhook because it arrived at the right URL.
- Return the correct HTTP status code for every outcome, including 4xx for client errors and 5xx for server failures; never answer an error with 200.
- Handle errors at every boundary with a defined response, a log entry, and no leaked internals; never let an unhandled error reach the user as a stack trace or a blank page.

## Apply the standing bar

- Hold this skill to the production bar: zero tolerance for vulnerabilities, rate-limit violations, unhandled errors, broken URLs, or guessed data.
- A system that fails any rule above is NEEDS-FIX, never counted live, no matter how complete the rest of the build looks.
- Verify by shipping, not by reading the pipeline: push a change, watch it flow through staging, roll it back with the flag, and confirm each step behaves as the rule requires.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a live check is blocked, report the blocked step and the exact evidence you do have instead of upgrading an unknown into a passing claim.
