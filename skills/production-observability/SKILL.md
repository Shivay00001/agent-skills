# Production Observability

## What this covers

Seeing a production system clearly: logs, metrics, traces, tests, and the discipline to read what the system is actually saying. Every rule below maps to one item from the Software Engineering Fundamentals list (Hussam Qamar, @hussam.qamar, 10 Nov 2026).

## The checklist

- Log every important decision, error, and boundary crossing with enough context to reconstruct it; never ship a silent failure.
- Monitor the four signals that matter — latency, traffic, errors, saturation — on every service; never run a service with no dashboard.
- Alert on symptoms users feel, with a runbook attached and a named owner; never alert on noise nobody will act on.
- Trace requests across services with distributed tracing and a shared request id; never debug a cross-service failure from one service's logs alone.
- Write structured logging (fields, not sentences) so logs can be queried; never rely on grepping free text in production.
- Send every error to error tracking with grouping, counts, and release attribution; never let an exception vanish into a log file nobody reads.
- Run uptime monitoring from outside the system on the paths users actually use; never declare the system up because its own process is alive.
- Cover behavior with automated testing at every level; never ship a change with no test that would catch its regression.
- Keep unit, integration, and end-to-end tests distinct in purpose and speed, and run the right level for the change; never replace an integration test with a unit test that mocks the integration away.
- Run load testing before a launch or a traffic spike, against production-like data; never learn the breaking point from real users.
- Debug from evidence: reproduce, isolate, and verify the fix against the reproduction; never fix by guessing and shipping.
- Profile before optimizing, and measure after; never optimize the part that feels slow instead of the part that is slow.
- Require code review on every change, with the reviewer checking the checklist in this library; never merge your own change unreviewed.
- Keep API documentation current with the shipped API, including errors and limits; never let docs describe an older version.
- Read documentation before assuming a library, API, or platform behaves a certain way; never code against a guess about someone else's system.
- Read error messages in full before acting on them; never paste an error into a fix attempt without reading what it actually says.
- Store and display every time in UTC, converting only at the edge for the user; never mix local times into stored data.
- Handle character encoding explicitly as UTF-8 end to end; never assume a string's encoding.
- Hunt memory leaks with profiles and heap snapshots, and fix the retention, not the symptom; never restart on a schedule to hide a leak.
- Track cost monitoring per service and per feature so a runaway bill is visible the same day; never discover spend at the end of the month.
- Set performance budgets for page weight, response time, and bundle size, and fail the build when they break; never let performance drift without a number attached.
- Track technical debt as named items with owners and dates, and pay it down on a schedule; never let debt accumulate silently until it blocks a launch.
- Build accessibility in from the start: keyboard paths, labels, contrast, and screen-reader order; never bolt accessibility on after launch.
- Make every page mobile responsive and test on a real small screen; never ship a layout that only works on a desktop.

## Apply the standing bar

- Hold this skill to the production bar: zero tolerance for vulnerabilities, rate-limit violations, unhandled errors, broken URLs, or guessed data.
- A system that fails any rule above is NEEDS-FIX, never counted live, no matter how complete the rest of the build looks.
- Verify by observing the system, not by reading the code: trigger an error, break a test, breach a budget, and confirm the signal fires and the record exists.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a live check is blocked, report the blocked step and the exact evidence you do have instead of upgrading an unknown into a passing claim.
