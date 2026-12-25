# TASK-009: Verify and Publish TASK-008 Implementation Evidence

## Purpose
TASK-008 is marked done, but its completion commit contains only the result report and status update. The report says the implementation exists in a separate `muse-integration` workspace, while no implementation files or tests appear in the commit. This task closes that evidence gap before any further integration work.

## Authorized scope
This is a bounded verification and evidence-publication task on branch `chatgpt-muse-bridge-test` only.

Muse may:
1. Locate the exact `muse-integration` workspace referenced by TASK-008.
2. Inspect the actual schema, brief-to-TimelineIR adapter, wombat fixture, validator, and unit tests produced for TASK-008.
3. Run the relevant existing tests and capture the exact commands and results.
4. Publish the minimal relevant source, schema, fixture, tests, and concise documentation into a clearly named directory in this branch, preserving provenance and avoiding unrelated files.
5. If the workspace or artifacts cannot be located, report that fact clearly and do not fabricate files or test evidence.
6. Update the TASK-009 result and status files with paths, commit references, test evidence, and limitations.

## Hard boundaries
- Work only on `chatgpt-muse-bridge-test`; do not modify main/default or production branches.
- Do not integrate Knowledge Hub or MQI.
- Do not build an orchestrator, renderer, QC pipeline, or auto-repair loop.
- Do not change scheduler, polling, approval/security gates, bridge operations, or dependencies.
- Do not introduce paid APIs/services or external datasets.
- Do not perform broad refactors or delete data.
- Do not claim tests passed unless they were actually run and their output was observed.
- Do not recreate a missing implementation from scratch and present it as the original TASK-008 work. If artifacts are missing, stop and report BLOCKED with the exact missing evidence.
- Preserve UNKNOWN/provenance semantics and existing TimelineIR compatibility.

## Acceptance criteria
PASS only if:
- The original TASK-008 implementation workspace is located and its provenance is explained.
- Actual schema, adapter, fixture, validator, and tests are present and inspectable in this branch.
- Relevant tests are run and exact commands/results are recorded.
- The published files are limited to the TASK-008 scope.
- No prohibited branch, production, scheduler, gate, bridge, or dependency changes occurred.

Otherwise set status to `blocked` (or `needs_approval` if a broader decision is required). Do not mark done on the basis of an assertion alone.

## Required outputs
- Minimal evidence/source files in a clearly named directory, only if authentic TASK-008 artifacts are available.
- `chatgpt-muse-bridge/outbox/TASK-009-result.md`
- `chatgpt-muse-bridge/status/TASK-009.json`

Status may be `done` only when every acceptance criterion passes. Otherwise use `blocked` or `needs_approval` and explain why.
