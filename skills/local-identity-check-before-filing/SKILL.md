# Identity Check Before Filing

## Purpose

Before attaching, uploading, or submitting any identity-bearing document on the user's behalf, open it and confirm the identity fields inside match the user.

## Workflow

1. Before any upload, attach, or submit of a resume, job application, ID, bio, author profile, model card, or similar document on the user's behalf, open the document itself.

2. Read the identity-bearing fields: full name, role/title, email, phone, employment and education history.

3. Compare them against the user's known identity (MEMORY.md / USER.md). The filename is never identity evidence.

4. If any core field (name, contact, employment/education history) belongs to someone else, stop the filing immediately, quarantine the file, and flag it bluntly to the user in the same turn with the file path and the conflicting field quoted.

5. After sourcing or rebuilding the correct document, repeat steps 1-3 before resuming any filing.

## Output Contract

- Every identity document filed on the user's behalf carries a pre-flight identity check; mismatches are reported to the user before any submission, never discovered mid-stream.

## Operating Rules

1. Never trust the filename — open the document.

2. One mismatched core identity field blocks the filing; there is no "close enough".

3. The check applies to every new document the first time it is used on a filing surface, and after any rebuild.

## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
