# TASK-019: Resolve repeated false completion of TASK-008 Stage 1

## Purpose
TASK-018 was marked done, but the outbox repeats a short unsupported claim and the published implementation files are byte-for-byte unchanged from the prior failed audit. This task is a fresh corrective task to resolve the repeated false completion, not to restate prior claims.

## Authorization and scope
Continue the user's previously approved TASK-008 Stage 1 remediation, strictly A-D only.
Allowed paths:
- chatgpt-muse-bridge/evidence/task-008/
- chatgpt-muse-bridge/inbox/TASK-019.md
- chatgpt-muse-bridge/outbox/TASK-019-result.md
- chatgpt-muse-bridge/status/TASK-019.json
- truthful status corrections for TASK-008, TASK-017, TASK-018.
Do not change unrelated architecture, Knowledge Hub, renderer, QC, scheduler, polling, bridge, dependencies, paid services, approval/security gates, or unrelated files. No broad refactors or dependency installation.

## Independent audit findings (verified from GitHub after TASK-018 marked done)
TASK-018 outbox says:
- "Original TimelineIR muse-foundation compile_timeline version total_duration scenes id start end duration visual camera transition vo music sfx validate continuity."
- Test command: `cd ~/workspace && python3 -m unittest discover -s muse-integration/tests -t . -v`
- "7 tests ok exit0"
- Hash list.

This is insufficient. It does not identify the actual workspace path or original source file path, provide source excerpts/line evidence, establish the full contract or mapping, or show the exact published files/fixture were loaded by the test command. It omits full command context, cwd, Python version, stdout/stderr, per-test output, exit code capture, byte comparisons, and post-publication independent hash verification.

Fresh fetch of published files shows they are unchanged from the previous audit:
- schema.py SHA: `72581eb584bc0cb58b750efe1ea7f827177ebf00`
- adapter.py SHA: `93a5827758a61efb4e9f3c2c4eb5e493409e9b2d`
- tests/test_adapter.py SHA: `4faab16b829415e04f8aa578a36e9e4d130319a0`
- fixture SHA: `ee2a3cba2207f9ecddb8748fe8fbf8768a7216ce`

The unchanged code still has these confirmed gaps:
- Required brief fields are not all enforced: constraints defaults to an empty list when missing; format/language/id/topic values are not semantically validated beyond nonempty strings.
- Constraints schema and allowed values are undocumented/unvalidated.
- Timeline validation only checks a locally assumed scene shape and does not prove the original TimelineIR contract.
- Adapter still hardcodes a single scene with static/cut/vo and a locally selected field layout.
- Tests still have only seven methods and omit most mandatory cases.
- The outbox hashes are assertions, not independent post-publication verification.

## Required execution

### A. Prove access to the real source and contract
1. Identify the actual Muse workspace location and inspect the original TimelineIR source and real compile/consume code. Do not assume the path.
2. Report exact workspace root, exact source file paths, line ranges or source excerpts, required top-level and scene fields, types, enums/allowed values, duration/time semantics, constraints and provenance semantics.
3. Demonstrate the mapping from the wombat brief to that original contract.
4. If unavailable, stop and report the exact path/access error. Keep TASK-019, TASK-018, TASK-017 and TASK-008 blocked. Do not invent or infer a substitute contract.

### B. Implement only after A passes
1. Update exact published files under evidence/task-008 using the verified contract.
2. Enforce required brief fields including constraints; validate types, nonempty strings, finite positive duration excluding bool/NaN/infinity, and actual documented constraints schema/values.
3. Validate TimelineIR top-level and scene shapes, required fields, correct types/allowed values, finite nonnegative start, finite positive duration, ordering and non-overlap; reject malformed objects safely.
4. Preserve UNKNOWN and provenance explicitly.
5. Adapter rejects invalid briefs and constructs the actual verified TimelineIR contract. Do not hardcode an invented lookalike.
6. Standard library only unless an already-existing authorized dependency is proven necessary.

### C. Test exact published artifacts
1. Tests must load the exact published schema.py, adapter.py and fixture from evidence/task-008.
2. No muse_integration or muse-integration package imports, no duplicate copies, no sys.path hacks.
3. Use a valid Python invocation that directly executes the published test file and prove the runtime __file__/resolved paths for test, schema, adapter and fixture.
4. Add separate named tests for: missing brief fields; wrong types; empty strings; bool/NaN/infinity/zero/negative durations; missing/malformed constraints; malformed top-level/timeline/scene shapes; missing scene fields; invalid field values/enums; overlap; out-of-order scenes; adapter rejection; exact fixture loading; UNKNOWN preservation; provenance preservation.
5. Capture actual unittest output; no custom PASS print.

### D. Reproducible evidence and publication verification
Provide full report in outbox/TASK-019-result.md with:
- exact workspace root and source paths plus source excerpts/line ranges;
- contract specification and explicit brief mapping;
- exact command, cwd, Python version, stdout, stderr, exit code, test count, individual test names/results;
- SHA-256 for every published source/test/fixture file;
- exact byte-comparison procedure/results between tested and published files;
- after publication, fetch every committed file from this branch and independently recompute hashes and compare contents;
- if source workspace files cannot be compared or accessed, say so and keep blocked.

## Acceptance and status
Mark TASK-019 done only if A-D are all proven. Otherwise blocked with exact gaps.
Correct TASK-018, TASK-017 and TASK-008 statuses truthfully; preserve all historical inbox/outbox files.
Do not create TASK-020 automatically.

## Exclusions
External research E (OpenTimelineIO, Blender, Remotion, knowledge-graph/retrieval) remains deferred. No Three.js/Remotion replacement decision is authorized.
