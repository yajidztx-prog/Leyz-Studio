# TASK-016: Make TASK-008 implementation and verification evidence real and consistent

## Context
TASK-015 was marked done, but independent inspection found:
- schema.py still lacks required finite-number checks, nonempty constraints validation, and robust type/value validation;
- tests contain only one bundled test method with a few assertions, not the required negative coverage;
- the test imports `muse_integration.adapter/schema` and loads `muse_integration/fixtures/wombat_brief.json`, while the published files live under `chatgpt-muse-bridge/evidence/task-008/`;
- no verifiable existing TimelineIR contract or byte-identity proof was published.
Therefore the reported test does not establish that the published evidence files were tested.

## Authorization and boundaries
Continue only the user's previously approved TASK-008 Stage 1 (wombat brief -> valid TimelineIR) within `chatgpt-muse-bridge-test`.
Allowed paths: `chatgpt-muse-bridge/evidence/task-008/`, TASK-016 inbox/outbox/status, and truthful status corrections for TASK-008/TASK-012/TASK-013/TASK-014/TASK-015.
No other project integration, Knowledge Hub, MQI, orchestrator, renderer, QC, auto-repair, scheduler, polling, bridge, OPERATIONS, approval/security gate, dependency, paid API, dataset, or broad refactor changes.

## Required steps
1. Locate and inspect the actual Muse workspace and the original TimelineIR contract (especially `muse-foundation/src/timeline_ir.py` and relevant adapter/creative-synthesis code). Record exact workspace path, source file paths, contract fields, and how the Stage 1 adapter preserves compatibility. If the workspace or contract cannot be verified, stop and mark blocked. Do not fabricate a contract.
2. Choose one canonical, self-contained test layout under `chatgpt-muse-bridge/evidence/task-008/`. The tests MUST import the exact published `schema.py` and `adapter.py`, and load the exact published fixture. Do not run a different `muse_integration` copy and claim it verifies these files. Use package-relative imports or a documented root-level command without sys.path hacks.
3. Implement validators for required brief fields id/topic/duration/format/language/constraints; nonempty strings; finite positive numeric duration excluding bool/NaN/infinity; documented constraints shape; nonempty TimelineIR scenes; scene field types/values; finite nonnegative start; finite positive duration; ordering/non-overlap; malformed shapes; and evidence/provenance including exact UNKNOWN preservation.
4. Adapter must reject invalid briefs, conform to the verified original TimelineIR contract, and avoid inventing scientific facts.
5. Add separately named standard-library tests covering each acceptance category: missing fields, wrong types, empty strings, bool/NaN/infinity/zero/negative durations, malformed constraints, malformed timeline/scenes, missing scene fields, invalid scene values, overlap, out-of-order scenes, adapter rejection, fixture loading, and UNKNOWN/provenance preservation. Ensure PASS is emitted only after the entire test suite succeeds.
6. Run the exact test command from the repository root. Capture full command, cwd, Python version, stdout, stderr, exit code, test count, and results.
7. Publish evidence with commit, branch, workspace path, source contract reference, exact tested file paths, SHA-256 hashes, and byte-for-byte comparisons between the exact tested files in the workspace and the published files. If a byte comparison cannot be performed, say so and do not claim identity.
8. After publishing, fetch/read the committed files again and verify their content and hashes. Ensure all paths in imports and fixture loading point to the exact published files used by the test.

## Acceptance
Mark TASK-016 and TASK-008 done only if every step is demonstrated. Otherwise mark blocked with precise remaining gaps. Do not rely on status labels or a one-line PASS report.
