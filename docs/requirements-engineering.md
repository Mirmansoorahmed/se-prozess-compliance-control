# Requirements engineering — SE-Prozess compliance control

Written 12 Dec 2026, calmly and before finalising the part
diagrams, at the owner's direction: first requirements
engineering, then planning, then fit to their infrastructure.
Sources: interview evidence (a) in
[`transcript-audit.md`](transcript-audit.md), regulation research
(b) in [`dora-ecb-controls.md`](dora-ecb-controls.md), our
proposal/assumptions (c). Design of record:
[`design-from-scratch.md`](design-from-scratch.md). Parts:
[`parts/00-overview.md`](parts/00-overview.md).

End goal: **compliance**. Fachbereiche build and maintain
applications; every change opens an SE-Auftrag in Octane
(~800/month); the Kontrolleinheit checks the SE-Prozess
rulebook (~88 pages, DORA + EZB + ISM + internal Vorgaben,
updated 2x/year). Quantitative 4x/year, qualitative 2x/year
with a human looking into documents. The 3-month rule: an
order is closed within 3 calendar months or it becomes an
Auffälligkeit (a).

## 1. Stakeholders

| Stakeholder | Interest | What they must get |
| --- | --- | --- |
| Kontrolleinheit (control unit) | Rulebook compliance with small team | Findings with owner/due date, flag-only qualitative pre-check, decision stays theirs |
| Bearbeiter (Fachbereich) | Build/maintain without bureaucracy surprises | Clear reminder naming the missing item + rule, one task per finding, reply tracked |
| Verantwortlicher / Freigeber | Accountable approval | Four-eyes enforced, approval evidence visible |
| Process Owner | SE-Prozess quality, automation decisions | Control catalogue, automatable/flag/human split, metrics |
| EZB / Jahresabschlussprüfer | Evidence on request | Re-performable waves: input hash, rule version, decisions |
| Werkstudent operator | Runs waves, chases replies | Simple CLI/runbook, drafts, no silent failures |
| IT security / data protection | Bank data stays inside | RBAC, audit log, no external AI, retention rules |

## 2. Goals

- G1 Catch missing documents and overdue orders at ~800/month
  scale without manual list reading.
- G2 Pre-check document quality so human qualitative time goes
  to judgement, not searching for empty paper.
- G3 Close the loop: reminder -> reply -> fresh-data re-check
  -> human decision -> evidence. Never blind-close.
- G4 Every finding cites its rule (control + rulebook version).
- G5 Fit their infrastructure timeline: SharePoint ending,
  Outlook interim Q1, TIM planned, Octane API later.

## 3. Functional requirements

Traceability: requirement -> part -> control/test. Status:
done = code+tests today, partial, planned = design only.

### Quantitative (Part 01)

| ID | Requirement | Part | Control / test | Status |
| --- | --- | --- | --- | --- |
| FR-Q1 | Ingest Octane export CSV/Excel, DE/EN headers, fail loudly on duplicates/unknown status/missing dates | 01 | data-quality findings; ingest tests | done |
| FR-Q2 | Flag required documents missing and due (Architektur, Sicherheit, Testkonzept, Freigabe; due at closure or after configured months) | 01 | CTRL-DOCS; demo counts | done |
| FR-Q3 | Flag orders open longer than 3 calendar months; exactly 3 months = due, not overdue | 01 | CTRL-AGE-3M; boundary tests | done |
| FR-Q4 | Flag self-approval (Freigeber = Bearbeiter) | 01 | four-eyes (b) | done |
| FR-Q5 | Flag stale security/backup evidence and missing ICT register entry for critical applications | 01 | freshness/register (b) | done |
| FR-Q6 | Output Auffälligkeiten Excel + JSON with owner, due date, severity, expected vs actual, rulebook version | 01/03 | report tests | done |
| FR-Q7 | Octane REST API adapter: read-only service account, metadata discovery, incremental pull, paging, same ingest as export | 01 | contract test export=API findings | planned |

### Qualitative (Part 02, exactly 3 sections)

| ID | Requirement | Part | Control / test | Status |
| --- | --- | --- | --- | --- |
| FR-L1 | Section A proof: flag carries template sections (Ziel/Architektur/Sicherheit/Test/Freigabe), evidence quote + page, confidence, rulebook version+section, human decision record | 02A | finding schema tests | done (section citation partial: version yes, section after rulebook access) |
| FR-L2 | Section B works: open real PDF/Word/Excel read-only, extract text, deterministic signals (empty, missing section, placeholder, missing Freigabe) | 02B | document tests, demo files | done |
| FR-L3 | Section B: scanned/broken/locked/oversized document = human-review flag, never pass; clean document still human decision | 02B | guard tests | done |
| FR-L4 | Section B: AI/DekaGPT pre-check flag-only, `human_review_required` always, confidence + evidence, never auto-pass/close/send | 02B | ai_triage tests, mock provider | partial (mock done, real internal model proposed) |
| FR-L5 | Section C API: document metadata API, file fetch inside bank only for qualitative wave, DekaGPT adapter interface, findings API/TIM update, RBAC + audit log | 02C | adapter contract tests | planned |
| FR-L6 | Used in qualitative wave 2x/year, sample or full per team decision; proof feeds EZB/audit evidence | 02 | wave runbook | partial |

### Finding loop (Part 03)

| ID | Requirement | Part | Control / test | Status |
| --- | --- | --- | --- | --- |
| FR-F1 | One Auffälligkeit per hit, stable ID, state machine, dedup across re-runs | 03 | workflow tests | done |
| FR-F2 | Reminder draft by code, human approves and sends; sent/reply dates + message-id tracked; never auto-send | 03 | outbox tests | done (draft/record), TIM sending planned |
| FR-F3 | Reply never trusted alone: fresh Octane data re-check before verified | 03 | re-check tests | done |
| FR-F4 | Two-key close: human accept AND fresh-data verify; return loops with reason | 03 | guard tests | done |
| FR-F5 | Escalation after reminder/loop limits to human owner | 03 | escalation tests | done (limits are assumptions) |
| FR-F6 | Evidence pack: input hash, rules/rulebook version, emails/replies, AI flags, human decision | 03 | evidence tests | partial |

### Rules / rulebook (Part 04)

| ID | Requirement | Part | Control / test | Status |
| --- | --- | --- | --- | --- |
| FR-R1 | Control catalogue YAML: source (DORA/EZB/ISM/internal), evidence, quant/qual, automatable/flag/human, owner, frequency, basis labelled (a)/(b)/(c) | 04 | controls-catalogue.yaml | done |
| FR-R2 | Findings cite control + rulebook version; section citation once rulebook available | 04 | finding schema | partial |
| FR-R3 | Rulebook update 2x/year: diff catalogue, review YAML like code, old waves keep recorded version | 04 | versioning process | planned |
| FR-R4 | No invented ISM meaning, no concrete DORA example claimed as hers | 04 | transcript audit | done |

### Reporting / evidence

| ID | Requirement | Part | Status |
| --- | --- | --- | --- |
| FR-E1 | Wave summary: counts by control/severity/ageing, missing-document rate, reply time | 01/03 | partial (summary sheet done, metrics planned) |
| FR-E2 | Audit re-performance: same input + same rules version = same findings | all | done (deterministic) |

## 4. Non-functional requirements

- **Security / data protection:** bank documents never leave the
  bank; no external AI for bank documents (external provider =
  ICT third party under DORA Art. 28-30 (b)); read-only Octane
  access; secrets in bank secret store, never repo; formula-
  injection and zip/size guards on ingest (done).
- **Auditability:** deterministic quantitative rules, audit log
  (who/when/model/prompt version/result/decision), input hash,
  rulebook version per finding.
- **Performance:** ~800 orders/month, quarterly wave a few
  thousand rows, qualitative documents in waves; current demo
  2,356 rows runs in seconds. No streaming needed at this scale;
  memory guard for large exports is a known roadmap item.
- **Availability:** control waves must not depend on AI uptime;
  deterministic fallback always runs. Export route works even
  if API/TIM are delayed.
- **Retention:** evidence packs and audit log retained per bank
  policy (to confirm); synthetic demo data clearly fictional.
- **RBAC:** Kontrolleinheit decides, Bearbeiter sees own
  findings, operator runs waves, read-only auditors.
- **Usability:** Kontrolleinheit/Werkstudent runbook in plain
  German/English, findings Excel familiar to the team, reminder
  drafts ready to approve, flags explainable in seconds
  (quote + page).
- **Honesty:** synthetic data labelled, planned adapters
  dashed in diagrams, assumptions listed, never auto-pass.

## 5. Constraints from the interview (a)

- SharePoint Auffälligkeitsmanagement-Board licences end
  end of 2026; Q1 2027 manual Outlook; TIM workflow tool
  promised with upload + automatic 14-day reminders.
- Octane export list today; Schnittstelle/API planned, no
  access or entity model known to us.
- DekaGPT mentioned as internal AI; API, document upload,
  retention unknown — triage use is our proposal (c).
- 88-page SE-Prozess rulebook and real control list not in
  our possession; she declined sharing for Datenschutz/
  Compliance/Sicherheit. Matching is designed, not claimed.
- Human decides qualitative quality: "da muss einfach ein
  Mensch reinschauen". Automation = vorprüfen/markieren only.
- Excel in their team = control/Auffälligkeiten lists,
  checklists, script output. Formulas were not her topic.

## 6. Infrastructure fit analysis

Their infrastructure first; our proposals secondary.

| Their tool | Fit | Integration point | Status |
| --- | --- | --- | --- |
| Octane | Source of truth for SE-Aufträge | Export ingest today; REST adapter later, same ingest | fits |
| Python script (theirs) | Pattern we model/extend | Rules engine, Excel out | fits |
| Excel lists/checklists | Team's working format | Findings Excel + JSON, summary, matrix | fits |
| SharePoint board | Ending, do not build on it | Migration source only | does not fit long-term |
| Outlook (Q1 interim) | Manual reminders | Draft + tracking records, human sends | fits interim |
| TIM Flow (planned) | Workflow/reminders | 1 task per finding, 14-day reminder, status back | fits when it lands; import format unknown |
| DekaGPT (internal) | Possible qualitative pre-check | Adapter interface, flag-only, inside bank | unconfirmed |
| Teams + Planner | Team organisation | Link findings in production (c) | secondary |
| Jira | Not mentioned by her | Alternative workflow only | secondary/rejected as primary |
| External AI | Bank documents would leave bank | None | rejected |
| Workbook formula checker | Posting context, not interview | Legacy module only | rejected as main story |

Deployment shape (production, inside bank): scheduled wave
job + findings store + adapters (Octane, TIM, document store,
DekaGPT) behind interfaces, RBAC, audit log, evidence packs.
Lab repo today proves rules/loop/triage on synthetic data; it
claims no bank connection.

## 7. Phased plan aligned to infrastructure timeline

| Phase | When / trigger | Deliverable | Exit criterion |
| --- | --- | --- | --- |
| 0 Design + requirements | now | This document, parts, diagrams | Owner/team can explain each part |
| 1 Quantitative | export available | Ingest, rules, findings Excel/JSON (done in lab) | Wave re-performable, counts verified |
| 2 Qualitative flag-only | documents available | Open files, signals, mock AI, human decision (done in lab) | No auto-pass path exists |
| 3a Outlook interim | Q1 2027, SharePoint ends | Reminder drafts + reply tracking | No finding lost in transition |
| 3b TIM workflow | TIM lands | Task per finding, auto-reminder, status sync | Loop state matches TIM |
| 4 Hardening | before pilot | Persistent findings store, RBAC, audit log, retention | Security review passed |
| 5 Pilot / UAT | rulebook + team access | Catalogue from real rulebook, labelled eval set | Kontrolleinheit accepts flags |
| 6 Octane API | Schnittstelle ready | REST adapter, contract test vs export | Identical findings both routes |
| 7 AI pilot | internal model approved | DekaGPT adapter, precision/recall eval | Recall target met, human decides |

## 8. Assumptions and open questions

Assumptions (c, confirm with team): document-due timing
(default 3 months), template sections, reminder/loop limits
(14 days, max reminders/loops in `se-rules.yaml`), cancelled
orders terminal, evidence freshness 12 months, four-eyes and
register controls from regulation research (b).

Open questions: Octane entity/status/fields, document storage
and attachment model, API auth/workspace/rate limits, TIM
import format and status model, DekaGPT API/upload/retention/
approval, ISM meaning and DORA/EZB/ISM clause mapping, exact
rulebook version and document list per change type, qualitative
sample vs full, retention periods, RBAC roles.

## 9. Acceptance criteria (summary)

- A quarterly wave on a fresh export produces deterministic
  findings; exactly-3-months orders are not flagged overdue.
- A missing-document finding loops reminder -> reply ->
  fresh-data re-check and closes only with human accept.
- A qualitative flag shows quote/page/confidence/rulebook
  version; no code path auto-passes a document.
- Every diagram box traces to code (solid) or a labelled
  planned adapter (dashed); counts in docs match test/demo
  output (106 tests, demo 429/434/443 at time of writing).
