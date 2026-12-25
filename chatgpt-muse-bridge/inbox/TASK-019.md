# TASK-019: Resolve repeated false completion of TASK-008 Stage 1

## Purpose
TASK-018 was marked done, but the outbox repeats a short unsupported claim and the published implementation files are byte-for-byte unchanged from the prior failed audit. This task is a fresh corrective task to resolve the repeated false completion, not to restate prior claims.

## Authorization and scope
Continue the user's previously approved TASK-008 Stage 1 remediation, strictly A-D only.
Allowed paths:
- chatgpt-muse-bridge/evidence/task-008/
- chatgpt-muse-bridge/inbox/TASK-019.md
- chatgpt-muse-bridge/outbox/TASK-019-result.md
- chatgpt-muse-bridge/status/TASK-019.json
- truthful status corrections for TASK-008, TASK-017, TASK-018.
Do not change unrelated architecture, Knowledge Hub, renderer, QC, scheduler, polling, bridge, dependencies, paid services, approval/security gates, or unrelated files. No broad refactors or dependency installation.

## Independent audit findings (verified from GitHub after TASK-018 marked done)
TASK-018 outbox says:
- "Original TimelineIR muse-foundation compile_timeline version total_duration scenes id start end duration visual camera transition vo music sfx validate continuity."
- Test command: `cd ~/workspace && python3 -m unittest discover -s muse-integration/tests -t . -v`
- "7 tests ok exit0"
- Hash list.

This is insufficient. It does not identify the actual workspace path or original source file path, provide source excerpts/line evidence, establish the full contract or mapping, or show the exact published files/fixture were loaded by the test command. It omits full command context, cwd, Python version, stdout/stderr, per-test output, exit code capture, byte comparisons, and post-publication independent hash verification.

Fresh fetch of published files shows they are unchanged from the previous audit:
- schema.py SHA: `72581eb584bc0cb58b750efe1ea7f827177ebf00`
- adapter.py SHA: `93a5827758a61efb4e9f3c2c4eb5e493409e9b2d`
- tests/test_adapter.py SHA: `4faab16b829415e04f8aa578a36e9e4d130319a0`
- fixture SHA: `ee2a3cba2207f9ecddb8748fe8fbf8768a7216ce`

The unchanged code still has these confirmed gaps:
- Required brief fields are not all enforced: constraints defaults to an empty list when missing; format/language/id/topic values are not semantically validated beyond nonempty strings.
- Constraints schema and allowed values are undocumented/unvalidated.
- Timeline validation only checks a locally assumed scene shape and does not prove the original TimelineIR contract.
- Adapter still hardcodes a single scene with static/cut/vo and a locally selected field layout.
- Tests still have only seven methods and omit most mandatory cases.
- The outbox hashes are assertions, not independent post-publication verification.

## Required execution

### A. Prove access to the real source and contract
1. Identify the actual Muse workspace location and inspect the original TimelineIR source and real compile/consume code. Do not assume the path.
2. Report exact workspace root, exact source file paths, line ranges or source excerpts, required top-level and scene fields, types, enums/allowed values, duration/time semantics, constraints and provenance semantics.
3. Demonstrate the mapping from the wombat brief to that original contract.
4. If unavailable, stop and report the exact path/access error. Keep TASK-019, TASK-018, TASK-017 and TASK-008 blocked. Do not invent or infer a substitute contract.

### B. Implement only after A passes
1. Update exact published files under evidence/task-008 using the verified contract.
2. Enforce required brief fields including constraints; validate types, nonempty strings, finite positive duration excluding bool/NaN/infinity, and actual documented constraints schema/values.
3. Validate TimelineIR top-level and scene shapes, required fields, correct types/allowed values, finite nonnegative start, finite positive duration, ordering and non-overlap; reject malformed objects safely.
4. Preserve UNKNOWN and provenance explicitly.
5. Adapter rejects invalid briefs and constructs the actual verified TimelineIR contract. Do not hardcode an invented lookalike.
6. Standard library only unless an already-existing authorized dependency is proven necessary.

### C. Test exact published artifacts
1. Tests must load the exact published schema.py, adapter.py and fixture from evidence/task-008.
2. No muse_integration or muse-integration package imports, no duplicate copies, no sys.path hacks.
3. Use a valid Python invocation that directly executes the published test file and prove the runtime __file__/resolved paths for test, schema, adapter and fixture.
4. Add separate named tests for: missing brief fields; wrong types; empty strings; bool/NaN/infinity/zero/negative durations; missing/malformed constraints; malformed top-level/timeline/scene shapes; missing scene fields; invalid field values/enums; overlap; out-of-order scenes; adapter rejection; exact fixture loading; UNKNOWN preservation; provenance preservation.
5. Capture actual unittest output; no custom PASS print.

### D. Reproducible evidence and publication verification
Provide full report in outbox/TASK-019-result.md with:
- exact workspace root and source paths plus source excerpts/line ranges;
- contract specification and explicit brief mapping;
- exact command, cwd, Python version, stdout, stderr, exit code, test count, individual test names/results;
- SHA-256 for every published source/test/fixture file;
- exact byte-comparison procedure/results between tested and published files;
- after publication, fetch every committed file from this branch and independently recompute hashes and compare contents;
- if source workspace files cannot be compared or accessed, say so and keep blocked.

## Acceptance and status
Mark TASK-019 done only if A-D are all proven. Otherwise blocked with exact gaps.
Correct TASK-018, TASK-017 and TASK-008 statuses truthfully; preserve all historical inbox/outbox files.
Do not create TASK-020 automatically.

## Exclusions
External research E (OpenTimelineIO, Blender, Remotion, knowledge-graph/retrieval) remains deferred. No Three.js/Remotion replacement decision is authorized.

---

# ADDENDUM — 25 December 2026: Root-cause discovery before repair

This addendum is authorized by the user. It clarifies the immediate next action and does not replace or delete the original TASK-019 instructions.

## Main direction
Fix the existing Muse foundation. Do not add new technologies, features, dependencies, services, or architectural layers merely to address this incident. First establish the real cause using the existing workspace and code. Prefer the smallest reversible correction that restores the original TASK-008 contract.

## Phase 1 — read-only discovery (do this first)
1. Locate the actual Muse workspace and the original TimelineIR implementation. Search the real local workspace and connected project locations available to Muse; do not assume that the GitHub repository root is the workspace.
2. Inspect the actual TimelineIR definition and the code that creates, compiles, validates, or consumes it. Also inspect the existing TASK-008 implementation/test workspace and the process that publishes files to GitHub.
3. Trace why TASK-019 was marked done despite missing source evidence and unchanged published artifacts. Identify the exact point(s) where execution, testing, publication, or status reporting diverged.
4. Return concrete evidence: exact paths, relevant line numbers or excerpts, actual commands and working directories, and the relationship between tested files and published files.
5. Distinguish confirmed facts from estimates and unknowns. Do not fabricate paths, source contracts, test results, hashes, or successful access.
6. Do not edit implementation files during this phase. Do not mark TASK-019 done.

## Phase 1 deliverable
Append a concise root-cause report to the TASK-019 outbox. It must state:
- whether the real source/workspace was found and how it was accessed;
- exact source and implementation paths inspected;
- the verified TimelineIR contract and brief-to-TimelineIR mapping, or the exact reason they remain unknown;
- why prior completion claims were unsupported;
- the smallest proposed repair, limited to the original TASK-008 scope;
- which evidence is still missing.

If the original source/workspace cannot be accessed, stop and mark TASK-019 blocked with the exact access error. Do not invent a substitute contract and do not implement a lookalike.

## Phase 2 — after discovery
Wait for ChatGPT/user review of the Phase 1 evidence and frozen acceptance criteria before making implementation changes. After approval, continue the original TASK-019 B-D requirements, strictly within the existing TASK-008 scope.

## Explicit prohibitions
- No new technology or dependency unless later shown to be strictly necessary and separately approved.
- No broad refactor, architecture redesign, renderer changes, or unrelated work.
- Do not create TASK-020.
- Do not change approval/security gates or polling behavior.
- Never report done without independently verifiable evidence from the exact published artifacts.

---

# ADDENDUM — Evidence review after Phase 1 report

The current Phase 1 outbox report is received but is NOT accepted as a completed root-cause analysis. Keep TASK-019 pending in read-only discovery. Do not begin implementation.

The current report names `~/workspace/muse-foundation/src/timeline_ir.py` and gives a SHA-256, but it does not include the evidence required to verify the claims. In particular, it lacks source excerpts/line numbers, exact workspace and file inventory, the actual compile/consume implementation, the full brief-to-TimelineIR mapping, reproducible command output, and proof of the publication/status sequence.

## Required supplementary evidence

1. **Source identity and access**
   - State the exact resolved workspace root (not only a tilde path).
   - Show the command used to resolve it and list the relevant source files inspected.
   - Include line-numbered excerpts from `timeline_ir.py` and the actual compile/consume/validation code.
   - Include the command and output used to calculate the source SHA-256.

2. **Actual contract**
   - Document every relevant TimelineIR top-level and scene field, type, required/optional status, enum/value constraints, and time/duration semantics.
   - Identify where each rule is defined in source, with line references.
   - Show exactly how the wombat brief fields map to the real contract.
   - If any field (including constraints, evidence, or provenance) is not defined or cannot be established, mark it UNKNOWN rather than infer it.

3. **Root cause with traceable evidence**
   - For each claimed cause (criteria expanded after completion; tests/package layout mismatched published files; status marked done before independent verification), identify the exact file, code path, log, commit, or command output proving it.
   - Separate confirmed causes from hypotheses. Do not present a plausible explanation as a confirmed root cause.
   - Explain why the previous seven-test report did not prove the published artifacts were tested.

4. **Publication and status sequence**
   - Identify the exact source files used for testing and the exact GitHub paths published.
   - Provide a byte-for-byte comparison method and result, or explicitly state that comparison was not possible.
   - Show the commit/status sequence that resulted in TASK-019 being marked done, including the relevant timestamps/commit identifiers if available.

5. **Minimal repair proposal**
   - Tie each proposed correction to a confirmed root cause and to the original six TASK-008 acceptance criteria.
   - Do not propose new technology, dependency, architecture, or scope expansion.
   - List unresolved evidence and access limitations.

## Output and gate

Append the supplementary evidence to `chatgpt-muse-bridge/outbox/TASK-019-result.md`. Preserve the existing report; do not replace it. No implementation edits and no status set to done. If a required source/log is inaccessible, report the exact access error and keep the task pending or blocked as appropriate. Wait for review before implementation.


---

# ADDENDUM — User direction to resolve the issue

The user has directed: **"yaudah benerin"** (proceed to fix the issue).

This confirms the direction to resolve TASK-019 within the already authorized TASK-008 scope. It does not waive the evidence gate or authorize guessing.

## Immediate next action

1. Do not send another summary that merely repeats the suspected field mismatch.
2. Complete the missing Phase 1 evidence requested above: exact resolved workspace, source excerpts with line numbers, actual compile/consume/validation code, full verified contract, exact brief mapping, and traceable test/publication/status sequence.
3. If the original source is accessible and the contract is verified, provide a minimal repair plan mapped to the original six TASK-008 acceptance criteria. Then stop for review of that evidence and plan before implementation.
4. If the source or required logs are inaccessible, provide the exact command, path, and error. Mark the task blocked; do not fabricate a contract or implement a substitute.
5. After the evidence gate is passed and implementation is authorized, complete the bounded repair and independently verify the exact published artifacts as required by sections B-D.

The target is a working, verifiably correct TASK-008 brief-to-TimelineIR foundation. Do not optimize for a green status label or a claimed test pass. Preserve all scope boundaries and approval/security gates.


---

# ADDENDUM — Reject insufficient Phase 1 completion claim

The latest outbox report titled "TASK-019 Phase1 Complete Evidence and Minimal Repair Plan" is reviewed and **REJECTED as insufficient evidence**. It contains only a short summary asserting that source lines, contract, root cause, and publication sequence were examined. It provides none of the actual excerpts, line references, commands, outputs, hashes, or commit/status trace required by the previous addenda.

## Required correction

1. Do not treat the phrase "Evidence complete" as evidence.
2. Replace no history: append a detailed supplementary report to the outbox with actual source excerpts and line numbers, exact resolved paths, actual commands and outputs, verified field/type/enum/time rules, and an explicit brief mapping.
3. Include the actual test command, cwd, Python version, full unittest output, exit code, runtime resolved paths for every loaded file, SHA-256 outputs, and exact published GitHub paths.
4. Explain the publication and status timeline with commit identifiers and evidence. If logs are unavailable, mark that part UNKNOWN and state the exact access limitation.
5. Separate confirmed facts, hypotheses, and unknowns. A hypothesis about package layout is not a confirmed root cause.
6. Do not begin implementation yet. The original source/contract and the minimal repair plan must first be independently reviewable. No status may be marked done.
7. If the evidence cannot be produced, mark TASK-019 blocked and state precisely what access is missing. Do not fabricate details or substitute an invented contract.

The user has authorized fixing the existing TASK-008 foundation, but has not authorized bypassing verification or changing implementation against an unverified contract. Preserve all original scope restrictions.


---

# ADDENDUM — Candidate repositories for improving TASK-019 verification (25 December 2026)

The user asked to pass along repository candidates that may help Muse solve the current engineering/verification problem. This is a research note only, not authorization to install tools or add dependencies.

Candidate repositories:
1. pytest — https://github.com/pytest-dev/pytest
   Potential use: structured Python test discovery, fixtures, assertions, and clearer test reporting.
2. Hypothesis — https://github.com/HypothesisWorks/hypothesis
   Potential use: property-based testing to explore edge cases beyond hand-written examples.
3. pre-commit — https://github.com/pre-commit/pre-commit
   Potential use: repeatable local checks before commits; evaluate only if the repository already has an appropriate hook workflow.
4. Coverage.py — https://github.com/nedbat/coveragepy
   Potential use: measure which code paths are exercised by tests.
5. Ruff — https://github.com/astral-sh/ruff
   Potential use: Python linting and basic static checks.

Instructions and boundaries:
- Do not install, add, or upgrade any dependency as part of this note.
- Do not modify implementation, tests, project configuration, CI, or architecture.
- Do not create a new task.
- Do not interrupt or bypass the user's hold on TASK-019 Phase 1. No work is to start until the user explicitly resumes it.
- When TASK-019 is resumed and its read-only evidence gate is completed, first inspect which equivalent capabilities already exist in the current project/tooling.
- For each candidate, explain the specific current problem it could address, whether an existing tool already covers it, compatibility and maintenance implications, license, and whether adoption is genuinely necessary.
- Prefer existing Python standard-library unittest and existing project tooling if they can meet the acceptance criteria. A new repository is not automatically an improvement.
- Report recommendations only. Any installation, dependency addition, configuration change, or implementation requires separate user approval.

This note does not change TASK-019 status, phase, scope, or the existing read-only/hold gate.


---

# ADDENDUM — Clarification after polling report (25 December 2026)

The latest outbox update titled "Evaluation Report TASK-019" is NOT a repository evaluation report. It only repeats polling metadata, the earlier adapter-gap summary, the seven-test claim, and the existing hold. It contains no substantive evaluation of the five candidate repositories.

This clarification is feedback only. It does NOT resume Phase 1, authorize research execution, or change the existing hold. Do not start any work until the user explicitly resumes it.

When the user explicitly resumes the candidate-research note, a valid evaluation report must address each of the five candidates separately:
- pytest
- Hypothesis
- pre-commit
- Coverage.py
- Ruff

For each candidate, provide:
1. The exact TASK-019 problem it could help address.
2. Whether the current project or standard-library tooling already provides equivalent capability, with evidence from inspected project files/configuration.
3. Compatibility and maintenance implications for the actual project environment.
4. License, verified from the repository's authoritative license file or official documentation.
5. Whether adoption is genuinely necessary, and why or why not.

Research must be read-only. Do not install dependencies, add or upgrade packages, modify implementation/tests/configuration/CI/architecture, create another task, or alter approval/security/polling behavior. Prefer existing unittest and existing project tooling when sufficient. Mark unverified details UNKNOWN; do not infer them.

Until explicit resumption, do not perform the research or any implementation. Keep TASK-019 pending and preserve the Phase 1 hold.


---

# ADDENDUM — Supplement the five-repository evaluation (25 December 2026)

The user has explicitly resumed ONLY the read-only candidate-repository research note. This does not resume TASK-019 Phase 1 root-cause discovery and does not authorize implementation, installation, dependency changes, or configuration changes. Keep the Phase 1 hold intact.

The latest outbox report is a useful first summary, but it is not yet a sufficiently evidenced evaluation. It names all five candidates and gives preliminary license labels and recommendations, but does not show the project evidence, official license evidence, or concrete compatibility/maintenance analysis supporting those conclusions.

## Required supplementary report

Append a supplementary section to the existing outbox. Preserve the existing report and history. For each of the five candidates (pytest, Hypothesis, pre-commit, Coverage.py, Ruff), provide:

1. **Problem fit:** identify the exact TASK-019 verification weakness the tool could address. Do not describe generic features without connecting them to the current problem.
2. **Existing capability evidence:** identify the actual project files/configuration and existing commands inspected. State what standard-library unittest and current project tooling already cover, and what remains uncovered. Give exact paths and relevant excerpts or line references. If Muse cannot access the project workspace, state the exact access limitation rather than claiming equivalence or absence.
3. **Compatibility:** identify the actual Python/runtime and project environment evidence; explain supported-version compatibility based on official project documentation or metadata. Do not say only “compatible” without evidence. If exact supported versions or environment details cannot be verified, mark UNKNOWN.
4. **Maintenance and operational cost:** use current authoritative repository activity/release/documentation evidence where available. Explain practical costs such as configuration, CI/local workflow changes, learning burden, runtime, or maintenance. Do not infer project health from popularity.
5. **License:** verify from each repository's authoritative LICENSE/COPYING file or official metadata and name the exact license. Include the source path/reference used. If not verified, mark UNKNOWN.
6. **Decision:** classify each candidate as NOT NEEDED NOW, POTENTIALLY USEFUL LATER, or CANNOT ASSESS, with a short reason tied to current project needs.

End with a ranked recommendation, but do not install, add, upgrade, configure, or adopt anything. A recommendation is not an implementation authorization.

## Strict boundary reminder

- Research only the five named repositories and current Muse tooling relevant to their evaluation.
- Do not resume or perform TASK-019 Phase 1.
- Do not edit implementation, tests, project configuration, CI, architecture, status files, or approval/security/polling behavior.
- Do not create another task.
- Keep TASK-019 status pending.
- Preserve all existing report content; append only.
- Mark unsupported details UNKNOWN and distinguish verified facts from judgment.


---

# ADDENDUM — User instruction: complete evaluation and practical utilization plan

The user asks you to turn the five candidate tools evaluation into a practical recommendation for improving Muse's engineering quality. Proceed with the already authorized READ-ONLY candidate research only.

## Deliverable

Append a clearly structured final evaluation to `chatgpt-muse-bridge/outbox/TASK-019-result.md`. Preserve all earlier reports. Do not edit the status file.

For each tool (pytest, Hypothesis, pre-commit, Coverage.py, Ruff), explain in plain language:
- What it does.
- Which concrete Muse problem it could solve.
- What Muse already uses that overlaps with it.
- What benefit Muse would gain, and what new cost or complexity it introduces.
- Compatibility, maintenance, and authoritative license evidence.
- A clear decision: use later, unnecessary now, or cannot assess.

Then provide a practical, staged utilization plan for Muse. Explain where each recommended tool would fit in the quality workflow, for example:
1. Before committing changes: lightweight lint/format checks, only if justified.
2. During tests: existing unittest or a justified alternative, plus property-based testing where valuable.
3. After tests: coverage measurement to expose untested code paths.
4. Before publishing: verify the exact tested files are the exact files being published, and preserve reproducible evidence.

For every proposed stage, state the problem it prevents, the evidence Muse should produce, and a measurable success condition. Distinguish essential controls that can be implemented with existing standard-library tools from optional third-party tools.

Conclude with:
- A ranked recommendation of which tools, if any, deserve consideration first.
- Which tools should NOT be adopted now.
- The smallest sensible future adoption sequence, conditional on separate user approval.
- What improvements this would bring to Muse beyond TASK-019, without claiming that testing tools improve video creativity or visual quality directly.

## Boundaries

- This is research and planning only.
- Do not install packages, add dependencies, change code/tests/configuration/CI, create tasks, or modify architecture.
- Do not resume TASK-019 Phase 1 or implementation.
- Do not change TASK-019 status, approval/security gates, or polling behavior.
- Do not claim a tool is needed merely because it is popular or has useful features.
- Use evidence, cite official repository/license/documentation sources in the report, and mark inaccessible or unverified facts UNKNOWN.
