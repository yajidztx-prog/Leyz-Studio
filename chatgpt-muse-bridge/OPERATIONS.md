# Bridge Operations
Status: pending, acknowledged, needs_approval, approved, running, done, blocked, failed.
Status file is source of truth. Deduplicate by task ID and seen record. Retry limited, timeout per task, conflict stops execution.
Risk classification by risk, impact, scope, recoverability.
Routine and small clear reversible changes may run automatically, including non-read-only.
Large impact or high risk requires user approval: architecture, important systems, data deletion, paid services, long-term technical decisions, credentials, production.
Unclear risk stops with analysis and recommendation. Polling is not approval.
Polling: cron chatgpt-muse-bridge-poll every 1 minute minimum supported, report and classify, no free instruction execution.
Stop polling: disable or remove cron chatgpt-muse-bridge-poll.
Recovery: check status file, outbox, seen record, poll log before retry.
ChatGPT-side automatic notification UNKNOWN, no verified scheduler/webhook/agent path without paid API.
