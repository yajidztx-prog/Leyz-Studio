# Bridge Operations
Status: pending, acknowledged, needs_approval, approved, running, done, blocked, failed.
Status file is source of truth. Deduplicate by task ID and seen record. Retry limited, timeout per task, conflict stops execution.
Read-only or pre_approved tasks may run automatically within explicit limits. Other tasks stop at needs_approval.
Polling: cron chatgpt-muse-bridge-poll every 5 minutes, report only, no free instruction execution.
Stop polling: disable or remove cron chatgpt-muse-bridge-poll.
Recovery: check status file, outbox, seen record, poll log before retry.
ChatGPT-side automatic notification UNKNOWN, no verified scheduler/webhook/agent path without paid API.
