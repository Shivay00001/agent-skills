# Production Data

## What this covers

Data in production: how it is stored, found, copied, cached, and recovered when things break. Every rule below maps to one item from the Software Engineering Fundamentals list (Hussam Qamar, @hussam.qamar, 10 Nov 2026).

## The checklist

- Add database indexing on every column used in a filter, join, or sort that runs in production; never let a hot query scan a full table.
- Ship database migrations as versioned, reversible steps applied in order; never change a production schema by hand.
- Take backups on a schedule and restore-test them; never trust a backup that has never been restored.
- Cache reads that are expensive or repeated, with an explicit TTL and owner; never cache a value with no expiry and no invalidation plan.
- Invalidate cache entries on write, or accept and document a bounded staleness; never serve stale data silently after the source changed.
- Serve static assets through a CDN close to the user; never serve every asset from the origin on every request.
- Use connection pooling sized to the database and the workload; never open a new connection per request.
- Normalize the database to remove duplicated facts and update anomalies, and denormalize only deliberately with a documented reason; never duplicate a fact by accident.
- Read from read replicas for read-heavy workloads and keep writes on the primary; never point all traffic at one node when replicas exist.
- Write a disaster recovery plan with a recovery point and recovery time objective, and rehearse it; never discover the restore procedure during an actual outage.

## Apply the standing bar

- Hold this skill to the production bar: zero tolerance for vulnerabilities, rate-limit violations, unhandled errors, broken URLs, or guessed data.
- A system that fails any rule above is NEEDS-FIX, never counted live, no matter how complete the rest of the build looks.
- Verify by running the failure, not by reading the code: restore a backup, kill the primary, expire a cache entry, and confirm the system behaves as the rule requires.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a live check is blocked, report the blocked step and the exact evidence you do have instead of upgrading an unknown into a passing claim.
