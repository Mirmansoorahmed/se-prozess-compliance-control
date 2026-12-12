# Part 03 — Finding loop (Auffälligkeit lifecycle)

![Finding loop](03-finding-loop.svg)

Requirements FR-F1..F6 in
[`../requirements-engineering.md`](../requirements-engineering.md).
Findings arrive from [Part 01](01-quantitative.md) and
[Part 02](02-qualitative.md); both use this same loop and
the shared findings store/state machine.

## Lifecycle

1. **Finding created:** stable ID, control, SE-Auftrag,
   application, owner (Bearbeiter), due date, severity,
   rulebook version, status. Re-runs deduplicate by ID.
2. **TIM task (planned):** one task per finding. Their
   timeline: SharePoint board ending, Q1 manual Outlook,
   then TIM with automatic reminders. In this repo the
   adapter is planned; drafts and tracking exist.
3. **Reminder email:** drafted by code, **human approves
   and sends**, never auto-sent. Reminder rhythm from the
   interview: after 2 weeks; limits in `se-rules.yaml`
   are assumptions to confirm.
4. **Bearbeiter fixes in Octane** (uploads document,
   closes order, corrects document) and replies by email.
5. **Reply tracked:** sent/reply dates, message-id, loop
   counter. A reply is evidence of communication, not of
   the fix.
6. **Fresh-data re-check:** new Octane export/API pull is
   checked again. Still missing -> loop back to reminder.
   Fixed -> verified, ready for human decision.
7. **Human decides:** Kontrolleinheit accepts, or returns
   with a reason into the loop. Qualitative findings are
   decided only here.
8. **Closed + evidence pack:** two-key close — human
   accept **and** fresh-data verify. Evidence pack keeps
   input hash, rules/rulebook version, emails/replies,
   AI flags, human decision for EZB/audit re-performance.
9. **Escalated:** no reply after reminders or loop limit
   -> human owner takes over. Nothing is silently dropped
   or blind-closed.

## Exists vs planned

Exists: state machine with guards (close needs named human
accept + verified re-check), email draft/approve/sent/reply
records, 14-day timer, escalation, 100-Auftrag simulation
(88 closed / 12 escalated, seed 20261212). Planned: TIM
task sync and status write-back.
