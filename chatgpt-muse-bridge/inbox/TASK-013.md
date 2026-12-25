# TASK-013: Corrective Completion of TASK-008 Stage 1

## Purpose
TASK-012 was marked done, but independent review found its published implementation still fails several explicit acceptance criteria. Complete the missing requirements without expanding scope.

## Verified defects to fix
- No separate wombat fixture exists in evidence/task-008.
- Brief validation does not validate non-empty strings, finite duration, constraints presence/shape, or safely handle malformed input.
- Timeline validation checks only field presence and overlap/order; it does not validate field types, finite/non-negative start, positive finite duration, non-empty required text, or provenance structure.
- Adapter does not validate the brief before conversion.
- Tests cover a happy path and overlap only; they do not cover the required negative cases or UNKNOWN/provenance preservation.
- Existing test's sys.path workaround is not proof that the documented project-root test command works.
- TASK-012 report does not provide exact test command, cwd, Python version, stdout, stderr, exit code, full changed-file list, or byte-identity evidence.

## Instructions
1. Reinspect the existing workspace and TimelineIR contract. Preserve compatibility. If workspace or contract cannot be verified, stop and report blocked; do not invent evidence.
2. Implement robust standard-library-only brief and TimelineIR validation exactly within TASK-012 requirements.
3. Ensure the adapter validates brief input before producing a minimal wombat demo TimelineIR. Keep unsupported scientific evidence marked UNKNOWN.
4. Add a separate wombat fixture and tests for every listed positive and negative case: missing fields, invalid types/values, non-positive/non-finite durations, malformed/missing constraints, missing scene fields, invalid scene values, overlap, out-of-order scenes, and UNKNOWN/provenance preservation.
5. Make the documented test command work from the project root without PYTHONPATH or ad hoc sys.path manipulation.
6. Run tests from the actual workspace. Record exact cwd, command, Python version, stdout, stderr, and exit code. Include a direct negative test showing invalid input is rejected.
7. Publish all tested implementation, fixture, and tests under chatgpt-muse-bridge/evidence/task-008/. Verify each published file is byte-identical to the tested workspace counterpart using SHA-256 or exact diff.
8. Update TASK-008 result/status and TASK-013 result/status truthfully. Do not mark either done unless every required criterion is demonstrated.

## Scope and safety
- Only branch chatgpt-muse-bridge-test.
- Only existing TASK-008 Stage 1 workspace and chatgpt-muse-bridge/evidence/task-008 plus its TASK-008/TASK-013 reports and statuses.
- No Knowledge Hub, MQI, orchestrator, renderer, QC, auto-repair, production, scheduler, polling, bridge, OPERATIONS.md, approval/security gate, dependencies, paid APIs, datasets, broad refactors, or unrelated cleanup.
- No changes to main/default branch.
- Preserve existing TimelineIR contract. If a compatible solution is impossible, stop and mark blocked/needs_approval.

## Acceptance criteria
PASS only when:
1. Brief and TimelineIR validation cover all required fields, types, values, and constraints.
2. Adapter validates input and produces valid compatible TimelineIR for the wombat fixture.
3. All positive and negative tests above exist and pass.
4. Project-root test command works without PYTHONPATH/sys.path hacks; exact execution evidence is recorded.
5. No new dependencies or protected/out-of-scope changes.
6. Evidence copies match tested workspace files byte-for-byte.
7. Reports list every changed file, exact tests and outputs, limitations, and criteria PASS/FAIL/UNKNOWN.

If any criterion is not met, mark TASK-013 and TASK-008 blocked and state exact gaps. A claimed PASS without inspectable evidence is not acceptable.
