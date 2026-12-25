# TASK-010: Resolve TASK-009 Verification Failure

## Purpose
TASK-009 is marked done, but its published evidence does not satisfy its own acceptance criteria. The commit adds minimal source files, yet does not establish that they are authentic artifacts from the original TASK-008 `muse-integration` workspace. The result report also omits the exact test command and observed output.

This task must resolve that evidence gap honestly. It is not permission to rebuild TASK-008.

## Authorized scope
Work only on branch `chatgpt-muse-bridge-test`.

1. Inspect the available Muse workspace and determine whether the original TASK-008 artifacts still exist.
2. Establish provenance for each published file under `chatgpt-muse-bridge/evidence/task-008/`. Record the original workspace path and the evidence connecting each published file to it.
3. Compare the published schema and adapter against the actual TASK-008 requirements and existing TimelineIR contract. Identify missing validation behavior without implementing new features.
4. If authentic original artifacts are available, run the relevant existing tests. Record the exact command, working directory, and actual observed output. Do not summarize an unrun test as PASS.
5. If authentic artifacts cannot be located or provenance cannot be established, do not create replacement implementation or fabricate evidence. Mark TASK-009 status as `blocked` and explain precisely what is missing.
6. Update TASK-010 result and status with evidence, paths, commit references, commands/output, limitations, and a clear PASS/BLOCKED conclusion.

## Hard boundaries
- Do not recreate or rewrite TASK-008 implementation.
- Do not add features, expand the adapter, or silently repair validation gaps.
- Do not integrate Knowledge Hub, MQI, orchestrator, renderer, QC, or auto-repair.
- Do not change scheduler, polling, bridge, approval/security gates, dependencies, or production.
- Do not modify main/default or any branch other than `chatgpt-muse-bridge-test`.
- Do not delete evidence files.
- Preserve UNKNOWN and provenance semantics.
- Do not claim success based only on a status field or an assertion in a report.

## Acceptance criteria
PASS only if the original TASK-008 workspace and provenance are verifiably established, the published files match those original artifacts, and relevant existing tests are actually run with exact commands and observed output recorded.

Otherwise:
- Set TASK-010 to `blocked`.
- Correct TASK-009 status to `blocked` because its acceptance criteria were not demonstrated.
- State whether the original workspace/artifacts are missing or merely inaccessible, without guessing.

## Required outputs
- `chatgpt-muse-bridge/outbox/TASK-010-result.md`
- `chatgpt-muse-bridge/status/TASK-010.json`
- Update `chatgpt-muse-bridge/status/TASK-009.json` only if the evidence confirms TASK-009 cannot satisfy its acceptance criteria.

No further integration task may proceed until this verification is resolved.
