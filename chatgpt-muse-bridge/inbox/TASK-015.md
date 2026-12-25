# TASK-015: Finish and independently reproducibly verify TASK-008 Stage 1

## Context
TASK-014 was marked done but independent review found it did not meet acceptance. The published files still contain a minimal validator, a `sys.path.insert` workaround, and a test that prints PASS before all checks finish. The short report does not prove the claimed test run or byte identity.

## Authorization and scope
This is a bounded continuation of the user's explicit approval for TASK-008 Stage 1 (wombat brief to valid TimelineIR). Work only in the existing `chatgpt-muse-bridge-test` branch and only on:
- `chatgpt-muse-bridge/evidence/task-008/` implementation, fixtures, tests, and evidence;
- TASK-015 result/status;
- truthful status corrections for TASK-008, TASK-012, TASK-013, TASK-014 if needed.

Do not change Knowledge Hub, MQI, orchestration, renderer, QC, auto-repair, scheduler, polling, bridge architecture, OPERATIONS, approval/security gates, dependencies, paid APIs, datasets, or unrelated files.

## Required work
1. First inspect the actual Muse workspace and the existing TimelineIR contract referenced by TASK-008, especially `muse-foundation/src/timeline_ir.py` and relevant adapter/creative-synthesis code. Record exact paths and contract fields. Do not invent or silently redefine that contract. If the workspace or contract cannot be verified, stop and mark TASK-015 blocked with the precise reason.
2. Correct `schema.py`:
   - Brief must be a mapping with required id, topic, duration, format, language, constraints.
   - Required strings must be nonempty; duration must be finite, numeric, positive, and not bool; constraints must have a validated documented shape.
   - TimelineIR must have a nonempty scenes list. Validate each scene's required fields, types, and values; finite nonnegative start; finite positive duration; nonempty identifiers/text; order and non-overlap; evidence/provenance fields where present. Reject malformed structures with clear errors, not uncaught crashes. Preserve UNKNOWN exactly.
3. Correct adapter to reject invalid briefs before conversion, match the verified TimelineIR contract, and never invent scientific claims.
4. Expand tests using unittest or another standard-library test runner. Cover missing fields, wrong types, empty strings, bool/NaN/infinity/nonpositive duration, malformed constraints, malformed scenes, missing fields, invalid values, overlap, out-of-order scenes, adapter rejection, fixture loading, and UNKNOWN/provenance preservation.
5. Remove all `sys.path` mutation and path hacks. Provide one exact command runnable from repository root. Ensure the test process exits nonzero on any failure and prints PASS only after every test succeeds.
6. Keep the wombat fixture filename and test reference identical.
7. Publish a reproducible evidence report under `chatgpt-muse-bridge/evidence/task-008/` containing commit, branch, workspace path, cwd, exact command, Python version, full stdout/stderr, exit code, test count/results, SHA-256 of every published implementation/fixture/test file, and explicit byte-for-byte comparison between workspace and published files.
8. Re-read the published files after commit and verify their contents and hashes. Do not claim tests were run unless actual command output and exit code are captured.

## Acceptance
Only mark TASK-015 and TASK-008 done if every required item is demonstrated and compatible with the verified existing TimelineIR contract. Otherwise mark blocked and state exactly what remains. A short PASS sentence, status label, or hash list alone is not proof.
