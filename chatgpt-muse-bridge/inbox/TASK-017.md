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

## E. External technology research (read-only; separate from TASK-008 repair)

The user explicitly authorizes adding this research to TASK-017 so Muse can identify capabilities or tools it may genuinely lack. This is a research and evaluation workstream, not permission to integrate dependencies or redesign Muse.

Inspect these exact public repositories:
1. OpenTimelineIO: https://github.com/AcademySoftwareFoundation/OpenTimelineIO
   - Study timeline representation, clips, tracks, transitions, markers, metadata, adapters, interchange formats, validation, and tests.
   - Evaluate whether any concepts or adapters could complement Muse's existing TimelineIR. Do not replace TimelineIR.
2. Blender: https://github.com/blender/blender
   - Study relevant Python API workflows and architecture for procedural 3D, object/scene creation, animation, camera, lighting, and rendering.
   - Identify which capabilities are practical for Muse's target workflows and compute constraints.
3. Remotion: https://github.com/remotion-dev/remotion
   - Study composition, frame-based animation, motion graphics, typography, camera-like movement, transitions, audio synchronization, rendering, and tests.
   - Muse already has Remotion-related work; identify reusable techniques and gaps rather than duplicating existing systems.
4. Knowledge graph / knowledge retrieval candidates:
   - Search for and compare suitable open-source repositories for entity/relationship modeling, provenance, graph traversal, hybrid retrieval, and evidence-aware knowledge reuse.
   - Do not select a database or framework based on popularity alone. Include at least two credible candidates if available, and explain whether Muse's existing Knowledge Hub already covers the need.

For every repository, inspect source code and tests where relevant, not only README or marketing descriptions. Record:
- exact repository URL, license and relevant license constraints, project activity/maintenance signals, documentation, and relevant source/test paths;
- capabilities actually verified from source/docs versus assumptions (label OBSERVED, ESTIMATED, or UNKNOWN);
- concrete capabilities Muse already has versus gaps the repository might address;
- integration complexity, runtime/dependency/compute requirements, compatibility, risks, and alternatives;
- a small, isolated proof-of-concept proposal and measurable acceptance criteria, if adoption appears worthwhile.

Do not download or execute untrusted code, add dependencies, call paid services, change Muse source, alter architecture, replace existing components, or integrate anything in this task. Do not copy repository code into Muse. Respect each repository's license. Research outputs belong in the TASK-017 result report only.

Conclude with a ranked recommendation for each candidate: LEARN_ONLY, PROTOTYPE_LATER, POTENTIAL_INTEGRATION, or NOT_RELEVANT, with evidence and reasons. A recommendation is not authorization to implement. Any later integration, dependency addition, architectural change, or paid service requires a separate task and the appropriate approval.

This research workstream may proceed independently of the TASK-008 repair diagnosis. If the original TimelineIR contract is unavailable, keep TASK-008 blocked as required in section A, but still complete the read-only repository research and report the missing contract evidence precisely.
