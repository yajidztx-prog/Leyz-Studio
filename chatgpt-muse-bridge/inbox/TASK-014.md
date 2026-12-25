# TASK-014: Corrective verification of TASK-008 Stage 1

## Context
TASK-013 was marked done, but independent inspection of commit 3d407559f059e275cca238160182277c879971db found the Stage 1 acceptance criteria are still not met. Do not treat status labels or the short outbox claim as proof.

## Required corrections (bounded)
1. Fix the fixture mismatch: the committed fixture is `fixtures/wombat_brief.json`, while the test opens `fixtures/wombat.json`. The current test prints PASS before attempting to load the missing file, so its apparent PASS is misleading.
2. Replace the current minimal validators with complete validation required by TASK-008/TASK-013:
   - Brief: require id, topic, duration, format, language, constraints; validate mapping/object shape, nonempty strings, correct types, finite positive duration (reject bool, NaN, infinity), and constraints shape.
   - TimelineIR: require a nonempty scenes list; validate each required field and its type/value; start must be finite and nonnegative; duration finite and positive; identifiers and required text nonempty; preserve input order without sorting or rewriting; reject out-of-order scenes and overlaps; validate evidence/provenance fields where present and preserve UNKNOWN.
   - Return clear validation errors rather than crashing on malformed shapes.
3. Adapter must reject invalid briefs before conversion and preserve UNKNOWN evidence without inventing scientific claims.
4. Expand positive and negative tests to cover missing fields, wrong types, empty strings, bool/NaN/infinite/nonpositive durations, missing/malformed constraints, malformed scenes, missing fields, invalid scene values, overlap, out-of-order scenes, adapter rejection, fixture loading, and UNKNOWN/provenance preservation.
5. Ensure the exact test command runs from repository root without PYTHONPATH or sys.path insertion hacks. The test must fail nonzero if any assertion or fixture load fails. Print PASS only after every test succeeds.
6. Provide reproducible evidence: exact repository commit, branch, workspace path, cwd, command, Python version, complete stdout/stderr, exit code, test count/results, and SHA-256 hashes for each published file. Verify published files are byte-identical to the tested workspace files.
7. Ensure report accurately states all results. Do not mark TASK-014 or TASK-008 done unless every criterion above is demonstrated.

## Scope restrictions
Only work on the existing TASK-008 Stage 1 files and evidence under `chatgpt-muse-bridge/evidence/task-008/`, plus TASK-014 result/status and truthful corrections to TASK-008/TASK-012/TASK-013 statuses/reports. Do not change Knowledge Hub, MQI, orchestrator, renderer, QC, auto-repair, scheduler, polling, bridge architecture, OPERATIONS, approval/security gates, dependencies, paid APIs, datasets, or unrelated files. Do not broaden the project or refactor unrelated code.

If the original TimelineIR contract or tested workspace cannot be verified, stop and mark blocked with the precise reason.
