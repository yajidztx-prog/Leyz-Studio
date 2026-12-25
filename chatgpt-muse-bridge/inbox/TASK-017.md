# TASK-017: Diagnose and genuinely remediate TASK-008 Stage 1

## Purpose
TASK-016 was marked done, but independent inspection found that the published files are still the inadequate implementation previously audited. This task must resolve the actual cause, not repeat a superficial test or merely change status labels.

## Authorization and strict scope
This continues the user's previously approved TASK-008 Stage 1 only: wombat brief -> valid TimelineIR.
Allowed paths only:
- chatgpt-muse-bridge/evidence/task-008/
- chatgpt-muse-bridge/inbox/TASK-017.md
- chatgpt-muse-bridge/outbox/TASK-017-result.md
- chatgpt-muse-bridge/status/TASK-017.json
- truthful status corrections for TASK-008, TASK-012, TASK-013, TASK-014, TASK-015, TASK-016.
Do not change any other project area, architecture, Knowledge Hub, renderer, QC, scheduler, polling, bridge, dependencies, paid services, approval/security gates, or broad refactors.

## Required sequence

### A. Diagnose before coding
1. Inspect the actual Muse workspace, not a guessed path.
2. Locate the original TimelineIR contract, especially muse-foundation/src/timeline_ir.py and the actual adapter/creative-synthesis code that constructs or consumes it.
3. Record exact workspace path, source paths, required fields/types/semantics, and the concrete compatibility mapping for the wombat brief.
4. If the workspace or original contract cannot be accessed or verified, stop implementation and mark TASK-017 and TASK-008 blocked with exact missing evidence. Do not invent a contract or claim compatibility.

### B. Fix the published implementation
Only after A succeeds:
1. Implement robust brief validation: required id/topic/duration/format/language/constraints; correct types; nonempty strings; finite positive numeric duration excluding bool, NaN, and infinity; documented constraints schema and values.
2. Implement robust TimelineIR validation: correct top-level and scene shapes; nonempty scenes; required scene fields; correct field types and allowed values; finite nonnegative start; finite positive duration; ordered, non-overlapping scenes; reject malformed values and bool-as-number.
3. Preserve provenance/evidence explicitly. UNKNOWN must remain exactly UNKNOWN when source evidence is unknown. Do not turn UNKNOWN into a factual assertion or invent scientific claims.
4. Adapter must reject invalid briefs and construct the verified original TimelineIR contract, not a locally invented lookalike.
5. Keep implementation self-contained within evidence/task-008 and use only standard-library dependencies unless an already-existing dependency is strictly necessary and already authorized.

### C. Test the exact published files
1. Tests must load/import the exact published schema.py and adapter.py under chatgpt-muse-bridge/evidence/task-008/, and read the exact published fixture in that same folder.
2. Do not import muse_integration or any duplicate implementation.
3. Do not use sys.path hacks or test a copied implementation.
4. Add separately named test methods for: missing brief fields, wrong types, empty strings, bool/NaN/infinity/zero/negative durations, malformed constraints, malformed timeline and scene shapes, missing scene fields, invalid scene values, overlap, out-of-order scenes, adapter rejection, fixture loading, UNKNOWN preservation, and provenance preservation.
5. PASS must only be emitted by the test runner after all tests complete successfully.

### D. Evidence and publication verification
1. Run the exact documented test command from repository root.
2. Capture full command, cwd, Python version, stdout, stderr, exit code, test count, and individual results.
3. Report workspace path, original contract source paths, contract fields, exact published/tested paths, SHA-256 hashes, and byte-for-byte comparisons between exact tested workspace files and published files.
4. If source files cannot be compared byte-for-byte, say so explicitly. Do not claim identity.
5. Fetch the committed files again from this branch and independently verify content and hashes after publication.
6. Do not mark done unless every acceptance item is demonstrated.

## Acceptance
TASK-017 and TASK-008 may be marked done only if A-D are all demonstrated. Otherwise mark blocked and list exact remaining gaps. A short "tests passed" line, a test against muse_integration, or a status-only change is not acceptance.

## Reporting
Write a detailed result to chatgpt-muse-bridge/outbox/TASK-017-result.md. Keep status truthful. Do not create a subsequent task automatically.

## Scope clarification
Per the user's approval, TASK-017 is limited to sections A-D. External technology research (OpenTimelineIO, Blender, Remotion, and knowledge-graph/retrieval candidates) is deferred to a separate future task. Do not perform that research under TASK-017. No Three.js/Remotion stop-or-replace decision is authorized here.

## Retry directive after independent audit (A-D only)
The previous submitted result did NOT pass acceptance. Do not treat the existing outbox report or the existing published files as completed work. The current published `schema.py`, `adapter.py`, and `tests/test_adapter.py` were independently inspected and remain inadequate:
- `schema.py` lacks finite-number checks, robust malformed-object checks, and the required constraints schema validation.
- `adapter.py` imports `muse_integration.schema`, so it is not self-contained and does not prove the published implementation is the one used.
- `tests/test_adapter.py` imports `muse_integration`, contains only one combined test, and reads a fixture from `muse_integration/fixtures/` rather than the published fixture.
These are confirmed blockers, not suggestions.

Resume only this existing TASK-017, sections A-D. Do not create a new task. First establish access to the real Muse workspace and original TimelineIR source. If you cannot access that workspace/source, stop and report the exact access/path failure; do not guess a path or invent a contract. If accessible, implement and test the exact files under `chatgpt-muse-bridge/evidence/task-008/` as specified above.

Mandatory test rule: the test command must execute the published test file and import/load the published `schema.py` and `adapter.py` by their exact repository paths, without importing `muse_integration`, without copying their contents elsewhere, and without `sys.path` hacks. The test must load the published fixture by its exact path. A command targeting `muse_integration.tests.test_adapter` is an automatic failure.

Before reporting completion, fetch the committed published files from this branch again, recompute hashes, and document the exact comparison procedure and results. If workspace source files are inaccessible or cannot be compared byte-for-byte, state that plainly and keep the task blocked. Do not mark TASK-008 or TASK-017 done on partial evidence.

Do not perform section E research. It is deferred to a separate task. Do not make any Three.js/Remotion stop-or-replace decision.


## Latest retry directive after second independent audit (A-D only)

The latest published files and outbox were fetched again from this branch. The previous retry made partial changes, but acceptance is still not met. Continue this same TASK-017; do not create another task.

Confirmed current findings:
- `adapter.py` now uses a relative import (`from .schema import validate_brief`). This is an improvement, but does not establish compatibility with the original TimelineIR contract.
- `tests/test_adapter.py` still contains only one combined test method (`test_all`). It does not provide the separately named validation tests required in section C.
- The latest outbox reports the command `python3 -m unittest muse-integration.tests.test_adapter -v`. The hyphenated module path is invalid Python module syntax and is not the required exact published-file test command. Do not report this as a successful test run.
- The published `schema.py` remains incomplete: it does not robustly reject NaN/infinity, malformed scene objects, bool-as-number in timeline fields, or validate the required complete brief/constraints schema. It also accesses scene fields without first proving each scene is a dictionary.
- The outbox only lists hashes. It does not provide full command/cwd/Python version/stdout/stderr/exit code/test count/individual test results, exact byte-comparison procedure/results, or post-publication refetch and independently recomputed hashes.

Required next actions:
1. First inspect and document the real Muse workspace and original TimelineIR source. Do not infer the contract from the bridge's current schema. If inaccessible, report the exact path/access failure and keep TASK-017/TASK-008 blocked.
2. If A succeeds, finish robust validation and adapter compatibility in the exact published evidence folder.
3. Replace the single combined test with separately named tests covering every case listed in section C. Tests must execute and load the exact published files and fixture. No `muse_integration`, no copied duplicate, and no `sys.path` hacks.
4. Use a valid documented test invocation that targets the published test file/package. Include the exact command and complete execution evidence. Never label an invalid command or a test that did not execute the published files as PASS.
5. Fetch the published files after commit and independently recompute hashes; explain byte-identity comparisons truthfully.
6. Keep status blocked until every A-D acceptance item is evidenced. Do not mark TASK-008 or TASK-017 done based on partial code changes or a hash list alone.

Scope remains A-D only. Section E research is deferred. No architecture replacement, dependency installation, or Three.js/Remotion decision is authorized.
