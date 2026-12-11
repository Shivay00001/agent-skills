# Production Reliability

## What this covers

Keeping a production system up, fair, and predictable under load and failure: traffic shaping, retries, failure isolation, scaling, and safe shutdown. Every rule below maps to one item from the Software Engineering Fundamentals list (Hussam Qamar, @hussam.qamar, 10 Nov 2026).

## The checklist

- Put load balancing in front of every service that runs more than one instance; never let one instance take all traffic while others idle.
- Enforce rate limiting per client, per route, and per resource, and return a clear 429; never let one caller starve the rest.
- Set a timeout on every outbound call, database query, and downstream dependency; never wait forever on a call that may never answer.
- Retry with exponential backoff and jitter, and cap total attempts; never hammer a failing dependency with immediate retries.
- Make every mutating operation idempotent with a client-supplied key; never charge, create, or send twice because a retry arrived twice.
- Put a circuit breaker around every flaky dependency and fail fast while it is open; never queue requests into a service that is already down.
- Route traffic through reverse proxies so backends stay private and TLS, compression, and routing live in one place; never expose an app server directly to the internet.
- Put an API gateway in front of public APIs for auth, throttling, routing, and versioning; never let each backend re-implement the same edge rules.
- Send slow or bursty work to message queues instead of doing it in the request; never block a user-facing response on work that can wait.
- Run background jobs with retries, dead-letter handling, and visibility into failures; never fire-and-forget a job with no way to see it fail.
- Schedule cron jobs with locking so only one instance runs at a time, and log every run; never let two schedulers run the same job twice.
- Prefer horizontal scaling (more instances) over vertical scaling (a bigger box) when load grows; never bet the system on a single machine getting larger.
- Build stateless services so any instance can serve any request; never store session or progress in instance memory.
- Expose health checks that report real readiness (dependencies up, migrations applied); never report healthy from a process that cannot serve.
- Shut down gracefully: stop taking traffic, finish in-flight work, then exit; never kill a process mid-request on deploy or scale-down.
- Defend against denial of service (DOS) with limits on connection, body size, and work per request; never let one request consume unbounded resources.
- Design for race conditions: use transactions, locks, or conditional writes wherever two writers can meet; never assume two requests arrive in a friendly order.
- Guard shared state for concurrency with the right primitive for the language and store; never mutate shared data from parallel paths without protection.
- Use async / await for I/O-bound work and keep the event loop free of blocking calls; never block a request thread on a slow call that could have awaited.

## Apply the standing bar

- Hold this skill to the production bar: zero tolerance for vulnerabilities, rate-limit violations, unhandled errors, broken URLs, or guessed data.
- A system that fails any rule above is NEEDS-FIX, never counted live, no matter how complete the rest of the build looks.
- Verify by breaking the system, not by reading the code: kill a dependency, double-send a request, flood a route, and confirm the behavior matches the rule.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- When a live check is blocked, report the blocked step and the exact evidence you do have instead of upgrading an unknown into a passing claim.
