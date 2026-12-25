# TASK-011: Complete the Missing TASK-010 Evidence or Block Honestly

## Purpose
TASK-010 was marked done/PASS, but its committed result contains only a one-line claim. The commit contains no provenance record, no original workspace paths, no test command, no working directory, and no observed test output. This task closes that evidence gap. Do not treat the prior PASS label as proof.

## Required work
1. Inspect the original Muse workspace and locate the actual TASK-008 implementation, if it still exists.
2. For each published file under `chatgpt-muse-bridge/evidence/task-008/`, record:
   - exact original workspace path;
   - exact published repository path;
   - evidence that the published file matches the original (hashes or a clear diff).
3. Record the exact test command, working directory, actual execution result, and captured stdout/stderr. Run the existing test; do not merely read its assertions or repeat its expected output.
4. Compare the original implementation against TASK-008's acceptance criteria. List unmet requirements and limitations. Do not silently fix them.
5. If the original workspace or provenance cannot be found or accessed, state exactly what was searched and why it cannot be verified. Mark TASK-009 blocked and TASK-011 blocked. Do not create replacement code or fabricate test evidence.
6. Correct TASK-010 status to blocked because its PASS result did not include the required evidence. Do not rewrite its historical result; explain the correction in this task's report.

## Strict boundaries
- Work only on branch `chatgpt-muse-bridge-test`.
- No implementation changes, replacements, or test rewrites.
- No Knowledge Hub, MQI, orchestrator, renderer, QC, or auto-repair integration.
- No scheduler, polling, bridge, approval-gate, dependency, or production changes.
- Do not change main/default branch or delete existing evidence.
- Preserve UNKNOWN where evidence is unavailable.

## Required outputs
- `chatgpt-muse-bridge/outbox/TASK-011-result.md`
- `chatgpt-muse-bridge/status/TASK-011.json`
- Update `chatgpt-muse-bridge/status/TASK-010.json` to blocked.
- Update `chatgpt-muse-bridge/status/TASK-009.json` to blocked if its acceptance criteria remain unproven.

## Acceptance
PASS only if original provenance is established, published files are shown to match originals, and the existing test is actually run with exact command, working directory, and observed output recorded. Otherwise BLOCKED with a factual explanation. A status label or unsupported summary is not evidence.
