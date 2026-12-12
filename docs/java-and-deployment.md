# Java option + deployment design

Owner question, 12 Dec 2026: can we use Java in this, because we
need deterministic behaviour? And deployment — how, where, on
what, and how will the team know it works? The team will see it:
a senior, Houda Qalouh and the others.

**Status: design/decision document only.** No code rewrite has
been done. The lab code today is Python (`se_control`, 115 tests,
demo counts 429/434/443, synthetic data only). Java is an option
to decide with the team, not a claim about DekaBank's stack.
Team facts are only what the interview gave
([`transcript-audit.md`](transcript-audit.md)): Houda Qalouh in
the Kontrolleinheit, a Process Owner involved for evidence, a
possible second conversation with a colleague, a Werkstudentin
who keeps Excel lists structured. A senior's name, the team's
preferred stack and the bank's approved runtime are **unknown —
questions to ask, not facts to invent.**

![Deployment diagram](deployment.svg)

## 1. Deterministic is a design property, not a language

Same input + same rules version + same reference date must give
byte-identical findings, in any language. Java does not make a
system deterministic and Python does not make it random. What
makes this tool deterministic, today and in any port:

- **No LLM in the quantitative path.** Age, document
  completeness, four-eyes and evidence freshness are plain
  rules over fields. AI/DekaGPT only flags qualitative
  documents for a human; it never passes, closes or sends.
- **Injected clock.** "Today" is a parameter (`--as-of`), never
  read silently inside a rule, so a quarterly wave can be
  re-performed later and give the same result. Exactly
  3 calendar months = due that day, not overdue.
- **Rules as reviewed data.** Thresholds, required documents and
  the qualitative template live in YAML
  (`se-rules.yaml`, `controls-catalogue.yaml`), versioned with
  the rulebook version recorded on every finding.
- **Sorted, stable output.** Findings have stable IDs, output
  rows are sorted, duplicate IDs fail loudly instead of being
  silently merged, unknown status/missing date becomes a
  data-quality finding instead of a silent pass.
- **Idempotency.** Re-running the same export, or re-uploading
  findings to TIM, creates no duplicates; closure needs fresh
  data verifying the fix **and** a named human accepting —
  never blind-close, never trust the reply alone.
- **Evidence hash.** Every wave records input hash, rules /
  rulebook / tool versions and counts, so an auditor can
  re-perform the wave from the evidence pack alone.

Any Java version must keep exactly these guarantees, proven by
porting the test suite, not by trusting the language.

## 2. Java vs Python for this tool — honest comparison

| Criterion | Python (today) | Java (option) |
| --- | --- | --- |
| Deterministic rules | Yes — design above, 115 tests prove it | Yes — same design, tests must be ported to prove it |
| Current code | Exists: ingest, rules, document triage, workflow state machine, AI mock, demo story | Nothing yet; rewrite cost is real |
| Document parsing | pypdf + openpyxl + zip/XML for docx, already guarded (size/zip/path) | Apache PDFBox + Apache POI, mature, similar guards needed |
| Excel in/out | openpyxl, findings Excel is the team's working format | POI, same capability, more boilerplate |
| Type safety / refactoring | Dynamic; mitigated by tests + ruff | Static types, compiler catches whole classes of error; better for a long-lived bank codebase handed between people |
| Enterprise fit | Fine for a scheduled batch job; depends on approved Python runtime in the bank | Spring Boot is a common bank standard; scheduling, REST clients (Octane/TIM), security, metrics come as standard parts |
| Integration | REST via standard HTTP client, fine at ~800 orders/month | Same, with mature client/security libraries; volume is tiny either way — governance is the hard part, not throughput |
| Packaging/deployment | venv/wheel or container; interpreter version must be managed | Single versioned artefact (jar/container), JVM version managed centrally in most banks |
| Iteration speed | Fast; good while rules/templates are still being confirmed with the team | Slower to change; better once requirements are stable |
| Team maintenance | Depends who reviews: unknown | Depends who reviews: unknown — **ask the senior** |

Volume settles nothing: ~800 SE-Aufträge/month, quarterly
quantitative waves, qualitative twice a year, daily reply
routine. Either language runs this in seconds. The decision is
about **who maintains it, on what approved platform, for how
long**.

## 3. Three options

**A. Stay Python.** Keep the tested lab code, harden it into a
scheduled batch job inside the bank (Phase 4). Fastest path to
a pilot; risk is only if the bank/team has no approved Python
runtime or nobody to review Python long-term.

**B. Java quantitative core + Python qualitative parsing.**
Java service owns ingest, rules, findings store, TIM/Octane
adapters and scheduling; Python keeps document text extraction
behind a small internal interface. Best of both, but two
runtimes to deploy, secure and patch — only worth it if both
stacks are already standard in the team.

**C. Full Java (Spring Boot + PDFBox/POI).** One artefact, one
runtime, static types, standard bank deployment. Cost: port
ingest/rules/workflow/document triage and all 115 tests;
demo-data story and YAML rules carry over unchanged, so
findings on the same synthetic export must match the Python
counts (429/434/443) exactly before anyone trusts the port.

**Recommendation.** Do not rewrite before the pilot questions
are answered. Keep Python for the lab/pilot (Option A), design
the boundaries so Option C is a port, not a redesign: rules in
YAML, findings schema stable, adapters behind interfaces
(Octane, TIM, DekaGPT), deterministic guarantees in §1 as the
acceptance test. If the senior/team says Java/Spring is their
standard and they will maintain it, choose C and port module by
module (below); choose B only if document parsing in Python is
explicitly wanted. The wrong reason to choose Java is
"deterministic"; the right reasons are maintainability,
approved platform and team ownership.

Questions for the team before deciding:

1. What stack does the Kontrolleinheit / Cloud-Competence area
   maintain today — is there an approved Python runtime, a
   Java/Spring standard, or both?
2. Who reviews and owns this after the Werkstudent period —
   the senior, Houda, the Process Owner's area?
3. Approved deployment platform: internal VM, container
   platform (e.g. OpenShift/Kubernetes), or scheduled batch
   system? Who operates it?
4. Octane/TIM integration standards: service account, API
   gateway, secrets vault, network zones?
5. DekaGPT: API or chat only, document upload allowed,
   retention/logging, approved triage use?

## 4. If Java is chosen — module mapping

| Python today (`src/se_control/`) | Java package (Spring Boot) | Notes |
| --- | --- | --- |
| `se_auftraege.py` ingest + quant rules | `ingest`, `rules.quantitative` | DE/EN headers, cp1252, duplicate-ID failure, 3-month boundary |
| `rules.py` / `evaluator.py` / `engine.py` | `rules` (YAML via SnakeYAML/Jackson) | Same `se-rules.yaml`; rules reviewed like code |
| `documents.py` qualitative opening | `documents` (PDFBox/POI) | Same guards: size, zip, path, scanned/broken = human flag |
| `ai_triage.py` provider + mock | `triage` provider interface | Mock first; DekaGPT adapter only after approval; flag-only enforced in type/result |
| `workflow.py` state machine | `workflow` | Same states/guards: no close without human accept + fresh verify |
| `report.py` Excel/JSON out | `report` (POI/Jackson) | Findings Excel stays the team's format; sorted stable output |
| `cli.py` (`se-control`) | Spring Boot app + scheduled job / CLI runner | `--as-of` clock injection kept; exit codes 0/1/2 kept |
| `workbook.py` legacy | not ported | Secondary/legacy module; leave behind unless team asks |
| tests (106) + demo generators | JUnit port + same synthetic story | Acceptance: identical findings counts on same export |

Deterministic guarantees in Java terms: `Clock` injected,
`LocalDate` calendar-month arithmetic for the 3-month rule,
sorted collections/`TreeMap` for output, stable finding IDs
(hash of order + control + rulebook version), idempotent
upserts in the findings store, SHA-256 input/evidence hashes,
no `HashMap` iteration leaking into output order, no system
time/randomness inside rules.

## 5. Deployment — where, on what, how

**Where:** inside the bank boundary only. Bank documents and
Bearbeiter names never go to public cloud or external AI.
This repo stays a synthetic lab model; production is a
separate deployment the team owns.

**On what (to confirm with the team, in preference order):**

1. The bank's container platform if one is standard
   (OpenShift/Kubernetes): one versioned container, scheduled
   job for waves, small service only if TIM/Octane callbacks
   need it.
2. An internal VM/server with a scheduler (cron/enterprise
   scheduler) if that is the team's pattern: same artefact,
   run as a batch job, no always-on service needed at this
   volume.
3. Never: a Werkstudent laptop, a personal cloud account, or
   SharePoint (ending) as the system of record.

**Environments:** dev (synthetic data only) -> test/UAT
(synthetic + pilot sample, Kontrolleinheit checks flags) ->
prod (real waves). Same artefact promoted through all three;
config differs, code does not. Rules YAML and rulebook version
are promoted like code, with review.

**Pipeline:** git -> CI (tests, lint, dependency/security scan)
-> artefact registry (versioned jar/container or Python wheel)
-> test deploy -> UAT sign-off (Kontrolleinheit/Houda,
Process Owner for evidence) -> prod approval (senior/Process
Owner) -> scheduled waves. Rollback = previous artefact +
previous rules version; findings store is append/state-based,
so a rollback never rewrites history.

**Connections (all planned adapters, none claimed today):**

- Octane: export file drop with checksum today; REST API
  later via read-only service account, incremental pull,
  same ingest so findings are identical either route.
- TIM Flow: one task per finding, 14-day reminder, status
  back into re-check; Outlook manual interim in Q1 while
  SharePoint ends. Reminder sending stays human-approved
  unless the team approves an automatic rule.
- Document store: metadata first, file fetch only for the
  qualitative wave, read-only, inside the bank.
- DekaGPT: internal model only, behind the triage provider
  interface, flag + evidence quote, audit log of model/prompt
  version; external AI rejected.
- Secrets: vault/approved secret store, never in repo or
  config files; least-privilege service accounts per adapter.

**Data:** persistent findings store (database) with stable
IDs, first_seen/last_seen, loop/reminder history, human
decisions; evidence packs retained per bank retention rules;
backup + restore drill before pilot; RBAC — Kontrolleinheit
decides, Bearbeiter sees own findings, Werkstudent operates
waves and drafts, senior/Process Owner approves releases and
rule changes.

**How the team knows it works:**

- Health/run report per wave: input rows, findings by control,
  counts reconciled against the export, exit code
  (0 clean / 1 findings / 2 error) alerted differently —
  findings are normal, errors page a human.
- Re-performance: evidence pack (input hash, rules/rulebook/
  tool versions, decisions) reproduces the wave exactly.
- Pilot acceptance: parallel manual sample in one quarterly
  wave, false-flag log reviewed with Houda/Kontrolleinheit,
  Process Owner sign-off before prod waves.
- Monitoring: scheduler success/failure, adapter errors,
  reminder/reply ageing, escalation rate; audit log for every
  flag, decision, reminder and closure.
- Rollout: pilot one application/quarter -> quarterly
  quantitative waves (4x/year) + qualitative waves (2x/year)
  + daily reply routine; quiet periods automate the next
  controls, as she described.

**Roles in deployment:** Werkstudent builds/runs lab and pilot
waves, prepares Auswertungen and reminder drafts; Houda /
Kontrolleinheit owns flags, decisions and UAT acceptance;
senior reviews code/architecture and approves prod release;
Process Owner owns rulebook versions and evidence sign-off;
Bearbeiter (Fachbereiche) upload documents, reply, fix in
Octane. Nobody deploys to prod alone, and the tool never
auto-passes, auto-closes or auto-sends.

## 6. What this document does not claim

No DekaBank stack, platform, senior preference or deployment
target is known; no Octane/TIM/DekaGPT access exists; Java has
not been started. The decision needs the team's answers in
§3. Until then Python lab code + this design is the honest
state: deterministic by design, deployable inside the bank,
portable to Java without changing rules, findings or evidence.

Daily operating rhythm (07:00 morning run, midday
12:00/13:00 re-check, tracking board, follow-up channels):
see `docs/daily-rhythm.md`.
