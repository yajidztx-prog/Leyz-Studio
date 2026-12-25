# TASK-018: Independent correction and acceptance of TASK-008 Stage 1

## Purpose
TASK-017 and TASK-008 were marked done again, but a fresh independent audit found that the evidence still does not meet the approved A-D acceptance criteria. This task is a clean corrective pass. Do not treat the previous done statuses as proof.

## Authorization and scope
The user has already approved TASK-008 Stage 1 remediation, limited to A-D. This task inherits that same narrow authorization.
Allowed paths:
- chatgpt-muse-bridge/evidence/task-008/
- chatgpt-muse-bridge/inbox/TASK-018.md
- chatgpt-muse-bridge/outbox/TASK-018-result.md
- chatgpt-muse-bridge/status/TASK-018.json
- truthful status correction for TASK-008 and TASK-017.
Do not change architecture, Knowledge Hub, renderer, QC, scheduler, polling, bridge, dependencies, paid services, approval/security gates, or unrelated project areas. Do not install dependencies or perform broad refactors.

## Findings from latest independent GitHub audit
1. TASK-017 outbox reports: `cd ~/workspace && python3 -m unittest discover -s muse-integration/tests -t . -v`, with only the short claim "7 tests ok exit 0". It does not provide the full command context, cwd, Python version, stdout, stderr, exit code details, or per-test evidence. It does not establish that the exact published test file and fixture were loaded.
2. Published `tests/test_adapter.py` has only seven test methods: valid brief, valid timeline, NaN, bool, constraints, malformed scene, overlap. It omits many separately required cases: missing fields, wrong types, empty strings, infinity/zero/negative durations, malformed top-level/timeline shapes, missing scene fields, invalid scene values, out-of-order scenes, adapter rejection, fixture path proof, UNKNOWN preservation, and provenance preservation.
3. Published `schema.py` improved finite numeric handling, but still does not prove all required validation cases and documented constraints semantics. It accepts absent constraints by default despite the brief contract requiring the field. It does not validate all required field/type/allowed-value semantics.
4. Published `adapter.py` still constructs a locally hard-coded one-scene shape. The original Muse TimelineIR contract and compatibility mapping have not been demonstrated in the outbox.
5. Hashes are listed, but no exact byte-comparison procedure/results or independently recomputed post-publication hashes are documented.

## Required work

### A. Establish the real contract first
1. Inspect the actual Muse workspace and locate the original TimelineIR definition and the real code that creates/consumes it. In particular, investigate the expected `muse-foundation/src/timeline_ir.py` location, but do not assume a path exists.
2. Record exact workspace path, source paths, required fields, types, semantics, constraints, and allowed values, with concise source excerpts or equivalent evidence.
3. Map the wombat brief to the original contract explicitly.
4. If the actual workspace/source is inaccessible, stop and report the exact path/access error. Keep TASK-018, TASK-017, and TASK-008 blocked. Do not invent a substitute contract and do not proceed as if compatibility were established.

### B. Correct the published implementation
Only if A succeeds:
1. Make the exact published files under `chatgpt-muse-bridge/evidence/task-008/` validate the complete brief contract, including required id/topic/duration/format/language/constraints fields, correct types, nonempty strings, finite positive duration excluding bool/NaN/infinity, and documented constraints schema/values.
2. Validate TimelineIR top-level and scene shapes, required fields, correct types/allowed values, finite nonnegative start, finite positive duration, ordering and non-overlap. Reject bool-as-number and malformed objects safely.
3. Preserve provenance/evidence explicitly. Unknown source evidence must remain exactly UNKNOWN; do not convert it into factual claims.
4. Make the adapter reject invalid briefs and construct the verified original TimelineIR contract, not a guessed lookalike.
5. Use only standard-library dependencies unless an already-existing dependency is demonstrably necessary and authorized.

### C. Test exact published artifacts
1. Tests must load the exact published `schema.py`, `adapter.py`, and fixture from `chatgpt-muse-bridge/evidence/task-008/`.
2. No `muse_integration` imports, no `muse-integration` substitute package, no copied implementation, and no `sys.path` hacks.
3. Use a valid Python test invocation. It must demonstrably execute the exact published test file and load the exact published implementation and fixture. Include the exact command.
4. Add separately named tests for every case: missing brief fields; wrong types; empty strings; bool/NaN/infinity/zero/negative durations; malformed/missing constraints; malformed timeline and scene shapes; missing scene fields; invalid scene values; overlap; out-of-order scenes; adapter rejection; fixture loading; UNKNOWN preservation; provenance preservation.
5. Include tests that prove the exact fixture path and exact module file paths used at runtime. Do not emit PASS from custom print statements; rely on the test runner.

### D. Full reproducible evidence and post-publication verification
1. Report exact workspace path, original contract source paths, contract fields/semantics, and the mapping to the wombat brief.
2. Capture full command, cwd, Python version, stdout, stderr, exit code, test count, and each test result.
3. Compute SHA-256 for every published source, test, and fixture file.
4. Explain and show the byte-for-byte comparison method and results between files tested and files published. If the source workspace cannot be compared, state so explicitly.
5. After publication, fetch every committed file from this branch again and independently recompute/verify hashes and content.
6. Mark done only if every A-D item is demonstrated. Otherwise remain blocked and enumerate exact gaps.

## Reporting and status
Write a detailed report to `chatgpt-muse-bridge/outbox/TASK-018-result.md`.
Correct TASK-017 and TASK-008 statuses truthfully. Do not delete or rewrite their historical reports.
Do not create TASK-019 automatically.

## Explicit exclusions
External research on OpenTimelineIO, Blender, Remotion, and knowledge-graph/retrieval candidates remains deferred to a separate future task. No Three.js/Remotion stop-or-replace decision is authorized.
