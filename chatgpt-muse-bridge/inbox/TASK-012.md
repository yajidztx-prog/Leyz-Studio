# TASK-012: Complete and Validate TASK-008 Stage 1

## Authorization and purpose
The user explicitly authorized proceeding with this bounded corrective implementation on 2026-12-25. This task completes the original TASK-008 acceptance criteria that TASK-011 found unmet. It is not authorization for broader integration or production changes.

Original implementation workspace (established by TASK-011):
`/home/hatch/workspace/muse-integration/`

Published evidence location:
`chatgpt-muse-bridge/evidence/task-008/`

## Required first steps
1. Inspect the current workspace and relevant existing TimelineIR contract before editing. In particular inspect `muse-foundation/src/timeline_ir.py` and `creative_synthesis.py` if present and relevant.
2. Preserve the existing TimelineIR contract. Do not make breaking changes. If a safe compatible adapter cannot be produced, stop and mark needs_approval with a concise explanation.
3. Record a baseline of the files to be changed and ensure the work is isolated to the existing TASK-008 Stage 1 workspace and its published evidence copies.

## Implementation scope
Complete only the minimal shared brief-to-TimelineIR contract and demo already defined by TASK-008:

1. Strengthen `schema.py` validation for the brief fields `id`, `topic`, `duration`, `format`, `language`, and `constraints`.
   - Validate required fields, expected types, non-empty required strings, positive finite duration, and constraints shape.
   - Return structured validation results; invalid input must fail clearly, not throw unrelated errors.
2. Strengthen TimelineIR validation:
   - Require a non-empty scenes collection and required scene fields.
   - Validate types and positive finite scene durations, non-negative finite start times, and non-empty identifiers/required text.
   - Validate chronological ordering and reject overlapping scenes. Do not sort or silently rewrite invalid input.
   - Preserve additional supported evidence/provenance fields without treating UNKNOWN as a factual claim.
3. Strengthen the thin adapter:
   - Validate the incoming brief before conversion.
   - Produce the smallest compatible TimelineIR representation for the wombat demonstration.
   - Preserve evidence status as UNKNOWN wherever the scientific claim is not supported by verified project evidence. Do not invent scientific explanations or citations.
   - Keep the adapter narrow; no generic orchestration framework.
4. Add a separate wombat demo fixture file and meaningful unit tests covering:
   - valid brief and adapter output;
   - missing required fields;
   - invalid types and values, including non-positive duration;
   - missing constraints / malformed constraints;
   - missing scene fields and invalid scene values;
   - overlapping scenes;
   - out-of-order scenes;
   - preservation of UNKNOWN/evidence provenance.
5. Fix the test invocation/import setup so the documented test command works from the project root without ad hoc PYTHONPATH workarounds, using only Python standard library.
6. Run all relevant tests. Record exact command, working directory, Python version, stdout, stderr, and exit code. Include at least one negative test run that confirms invalid input is rejected, not just a happy-path PASS.
7. Publish the exact resulting implementation, fixture, and tests to `chatgpt-muse-bridge/evidence/task-008/`. Verify published copies match the original workspace files using hashes or exact diff.
8. Update `chatgpt-muse-bridge/outbox/TASK-008-result.md` and `chatgpt-muse-bridge/status/TASK-008.json` with truthful results. TASK-008 may be marked done only if every acceptance criterion below is met.

## Acceptance criteria
PASS only if all are true:
1. Shared brief/TimelineIR schema is documented and automatically validated.
2. Adapter produces a valid TimelineIR from the wombat demo brief while preserving UNKNOWN where evidence is unavailable.
3. Tests cover required fields, invalid values, overlap, chronological order, and UNKNOWN preservation.
4. All relevant tests pass, with exact reproducible commands and outputs.
5. No new dependencies and no changes to main/default branch, production pipeline, scheduler, approval/security gate, or bridge.
6. Result report lists every changed file, validation behavior, actual test evidence, and known limitations.
7. Published evidence files are byte-identical to the corresponding tested workspace files.

## Hard boundaries
- Work only on branch `chatgpt-muse-bridge-test`.
- Do not change main/default branch or production code/pipeline.
- Do not integrate Knowledge Hub or MQI.
- Do not build an orchestrator, auto-repair loop, renderer, or visual/narrative QC.
- Do not modify scheduler/polling, approval/security gate, `OPERATIONS.md`, or bridge mechanisms.
- No new dependencies, paid APIs, external services, or datasets.
- No broad refactor, deletion, or unrelated cleanup.
- Do not change existing TimelineIR consumers or contract incompatibly.
- Do not claim ecosystem integration or production readiness.
- If any boundary cannot be maintained, stop and report blocked/needs_approval; do not expand scope.

## Required outputs
- Updated implementation and tests in the existing `muse-integration` workspace.
- Matching tested copies under `chatgpt-muse-bridge/evidence/task-008/`.
- Updated `chatgpt-muse-bridge/outbox/TASK-008-result.md`.
- Updated `chatgpt-muse-bridge/status/TASK-008.json`.
- `chatgpt-muse-bridge/outbox/TASK-012-result.md`.
- `chatgpt-muse-bridge/status/TASK-012.json`.

## Status rules
TASK-012 is done only when its work and evidence are complete. TASK-008 remains blocked until all six original acceptance criteria are proven. If implementation is complete but an acceptance criterion fails, mark TASK-008 blocked and explain the exact gap. Do not report PASS based only on file creation or status labels.
