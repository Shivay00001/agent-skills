---
name: root-cause-fix
description: Use whenever fixing a bug, debugging, patching, or auditing code for band-aid fixes. Triggers on "bug fix", "debug", "patch", "root cause", "why does this keep breaking", "workaround", or any code change made to silence an error. AI (and humans) often patch the symptom — error hides, problem stays. This skill finds patches and converts them to root fixes.
---

# Root-Cause Fix

**The rule: never fix the symptom twice.** If the same area breaks again, the first fix was a patch. Find the cause, fix at the source, delete the patch.

## Prompt 1 — Patch-hunt (audit)

Scan the target code for band-aids. For each hit report: `file:line`, what it hides, suspected root cause, severity (HIGH = data loss / silent wrong output / security; MED = wrong behaviour under edge cases; LOW = cosmetic / debt).

Patterns to grep and eyeball:
- **Swallowed errors** — empty `catch {}`, `catch (e) {}`, `except: pass`, catch-and-continue with no log/rethrow, `.catch(() => {})`.
- **Retry/timeout masking races** — `setTimeout` to "wait for" something instead of awaiting the real signal; retries with no backoff or no failure surfacing; polling for state another component owns.
- **CSS specificity wars** — `!important` overrides, inline `style="...!important"`, ever-longer selectors fighting a base rule that should just be fixed.
- **Null-checks hiding bad data** — `x?.y?.z ?? default` chains, `|| ''` / `|| 0` papering over a producer that emits wrong/missing values.
- **Magic-number tweaks** — constants nudged until output "looks right" (`+1`, `* 0.99`, thresholds with no derivation comment).
- **Duplicated logic** — same function copy-pasted in 2+ places (they will drift; one gets fixed, the other doesn't).
- **Commented-out code / TODO / FIXME / HACK / XXX** — debt markers; commented code is dead weight, version control remembers.
- **String-matching control flow** — branching on error message text, user-agent sniffing, `includes('...')` on HTML.
- **Fallback-to-stale** — serving cached/old data silently when the fresh path fails, with no staleness signal.
- **Validation at the wrong layer** — re-checking inputs deep inside instead of once at the boundary; or the reverse, trusting unvalidated input at the sink.

Quick greps (adapt extensions):
```
grep -rnE "catch\s*\(\s*\w*\s*\)\s*\{\s*\}|except[^:]*:\s*pass|TODO|FIXME|HACK|XXX" <dir>
grep -rn "!important" <dir> --include=*.css --include=*.html | wc -l
grep -rn "setTimeout" <dir> --include=*.js | grep -vE "debounce|throttle|animation|delay"
```

A hit is not automatically a bug — judge it. A labelled, deliberate guard (with a comment saying why) is engineering; an unlabelled silencer is a patch.

## Prompt 2 — Root-fix converter (one patch at a time)

1. **Reproduce first.** Write/run the smallest case that shows the original failure the patch was hiding. If you can't reproduce it, say so — don't guess-fix.
2. **Trace to the source.** Follow the bad value / wrong state back to where it's produced. The root is usually upstream of where the patch sits.
3. **Fix at the source.** Change the producer, the contract, or the base rule — not the consumer's tolerance.
4. **Remove the patch.** Delete the band-aid in the same change. If removing it breaks something else, that something else was depending on the lie — fix that too or stop and report.
5. **Regression test.** Add a test that fails on the old code (patch removed, root unfixed) and passes now. No test = the patch will grow back.
6. **Verify.** Full relevant test suite green; behaviour unchanged except the bug; live read-back if deployed.

**If the root cause is outside your reach** (third-party bug, platform limit, another team's code): say so plainly, keep the patch, and label it in code: `// PATCH: <what it hides>; root cause: <where>; remove when <condition>`. An unlabelled patch is a future mystery; a labelled one is a decision.

## Workflow

1. Patch-hunt (Prompt 1) → severity-sorted list. Don't fix during the hunt.
2. Fix HIGH first, one at a time (Prompt 2 each). Batch only independent, test-covered fixes.
3. Anything not safe to fix now stays on the list with severity + proposed root fix — never silently dropped.

## Verification gate (all must pass before claiming fixed)

- [ ] Original failure reproduced before the fix, gone after
- [ ] Patch removed (or labelled with root cause + removal condition)
- [ ] Regression test added and green; existing suite green
- [ ] No behaviour change beyond the bug (diff reviewed)
- [ ] If deployed: live version verified by content (md5/read-back), neighbours spot-checked

---
*Source: written in-house 2026-12-11, inspired by Himanshu Kumar's reel (instagram.com/reel/DgP_Imfu97O) — "AI patches, root cause stays." His gated prompts were not used; these are original equivalents.*
