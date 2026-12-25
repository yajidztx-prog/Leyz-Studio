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
