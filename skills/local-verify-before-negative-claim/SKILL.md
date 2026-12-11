# Verify Before a Negative Existence Claim

## Purpose

Never tell the user a site, service, API, or endpoint does not exist without first running a live check of the exact thing.

## Workflow

1. When you are about to claim that a domain, service, API, app, or endpoint does not exist (or is dead/unavailable), stop and run a live check of the exact identifier first: DNS resolve / HTTP fetch of the exact domain, or open the exact URL via the browser. Quote the tool, the exact target, and the result in the same turn as the claim.

2. Report one of three distinct outcomes: "exists and reachable", "exists but not reachable from here" (bot protection, region block, timeout), or "not found after a live check". Never collapse the first two into the third.

3. If you cannot run the check (no network route, tool unavailable), say exactly that — do not assert non-existence by default.

4. Before letting a negative claim drive downstream work (dropping providers from a build, closing a lead, telling the user to give up), record the check that backed it.

5. If the user corrects a non-existence claim, live-check their identifier with the same method and walk the claim back in the same turn.

## Output Contract

- Every negative existence claim ships with a quoted live check (tool + exact target + result) in the same turn.

- Build or routing decisions downstream of a negative claim record the check that backed them.

## Operating Rules

1. Training-data knowledge of non-existence is never evidence; the live check is.

2. "Temporarily unreachable" and "does not exist" are different claims — never report one as the other.

3. Stale dashboard or cached console data is a reason to re-check, not a verdict (e.g. re-verify a claimed noindex tag in headers and HTML before reporting it).

## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
