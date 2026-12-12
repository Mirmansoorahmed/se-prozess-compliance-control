# SE-Prozess Compliance Control — `se-control`

> **FICTIONAL LAB PROJECT — synthetic data only.**
> The company in the demo data, "RheinMain Wertpapierhaus GmbH", is invented.
> There are no real users, no real bank data, and no production use.

## The story

**Situation / Problem.** Business units build and maintain software.
Every change needs a software-development order (SE-Auftrag) with
required documents — architecture, security, test concept, approval —
uploaded and the order closed on time. At ~800 SE-Aufträge per month
nobody can check that by hand. A control unit checks compliance with
the rulebook (in the interview that prompted this project: an
~88-page SE-Prozess bundling DORA + EZB + ISM + internal Vorgaben;
see [`docs/transcript-audit.md`](docs/transcript-audit.md) for what
was actually said, timestamped).

**What this tool does.** `se-control se-auftraege` runs the
quantitative control over an export list: order still open after
3 months, required documents missing and due, self-approval,
stale evidence — each becomes an **Auffälligkeit** with owner,
due date and severity, written as Excel + JSON. Findings loop
through reminder/reply tracking and are closed only after a human
accepts **and** a fresh export verifies the fix — never blind.
Qualitative checking opens the real documents and only flags
(empty, missing sections, placeholders) for human judgement;
it never auto-passes.

**Secondary module.** The original workbook formula checker
(`se-control workbook.xlsx rules.yaml`, totals/errors/approvals
from YAML rules) came from the job-posting Excel/IDV context, not
from the interview. It stays as a legacy/secondary module below —
the compliance control above is the main story.

**Limitations (honest).** Lab project, synthetic data, no Octane/TIM
connection, no real export format claimed, document-due timing and
template sections are assumptions to confirm with the owning team.
AI triage is a deterministic mock behind a provider interface.

## Quickstart

Windows: download the repository ZIP, extract it, and run
**`demo\run-demo.bat`**.
PowerShell: `powershell -ExecutionPolicy Bypass -File demo\run-demo.ps1`
Linux/macOS: `bash demo/run-demo.sh`

This generates synthetic data, runs the quantitative check
(2,356 orders → 429 Auffälligkeiten), qualitative file triage
(5 flags), and a 100-order finding-loop simulation (88 closed,
12 escalated), then writes an HTML report
(`demo/output/demo-report.html`) plus findings Excel/JSON.
No API keys are required; network access is only needed for the
first dependency install. Local setup and troubleshooting:
[`docs/demo-tutorial.md`](docs/demo-tutorial.md).

For development, install the package in a virtual environment:

```bash
python3 -m venv .venv
.venv/bin/pip install -e .
```

## Architecture

Designed from scratch, compliance-first, after the transcript
audit: [`docs/design-from-scratch.md`](docs/design-from-scratch.md)
is the design of record — §0 rules first (DORA law + EZB/ECB
Central Bank supervision + ISM + internal Vorgaben -> SE-Prozess
rulebook -> control catalogue -> quantitative rules + qualitative
template), five basic control examples, the existing tool landscape
(Octane, Python script, Excel, SharePoint -> Outlook -> TIM,
DekaGPT), rulebook matching, Octane API data path, then problem,
principles, actors, domain model, architecture, data-flow loop,
phases 0–7, testing, production plan, open questions. The
88-page rulebook itself is not in this repo; matching is designed,
not claimed.

### Architecture diagrams

All diagrams are SVG and render directly on GitHub. A linked index
of every document and diagram is in
[`docs/README.md`](docs/README.md).

**Design from scratch — compliance-first architecture**

![Design from scratch architecture](docs/design-architecture.svg)

**System architecture**

![System architecture](docs/architecture.svg)

**End-to-end data flow — finding loop**

![End-to-end data flow](docs/data-flow.svg)

**Tools and communication — how the parts exchange data**

![Tools and communication](docs/tools-communication.svg)

**Parts overview — separate, connected parts**

![Parts overview](docs/parts/00-overview.svg)

**Part 01 — quantitative control**

![Part 01 quantitative control](docs/parts/01-quantitative.svg)

**Part 02 — qualitative control (flag-only, human decides)**

![Part 02 qualitative control](docs/parts/02-qualitative.svg)

**Part 03 — finding loop (reminder, reply, re-check, verified close)**

![Part 03 finding loop](docs/parts/03-finding-loop.svg)

**Part 04 — rules and rulebook matching**

![Part 04 rules and rulebook](docs/parts/04-rules-rulebook.svg)

**Deployment — inside the bank, test before production**

![Deployment](docs/deployment.svg)

## SE-Auftrag compliance control (main)

Quantitative + qualitative control over an *export list*:
`se-control se-auftraege` ingests a CSV/Excel export of
SE-Aufträge (software-development orders) — read-only, tolerant
German/English header mapping — and flags **Auffälligkeiten**:

- **Age (quantitative):** still open after the configured deadline
  (`age_gt_months: 3` in `se-rules.yaml`). Exactly 3 calendar months
  old is due that day, not overdue; one day later it is flagged.
- **Document completeness (quantitative):** required documents
  (`required_documents` in YAML) missing **and due** — due at
  closure or after `document_due_months` (default 3, an assumption
  to confirm with the owning team; `0` flags immediately). Closed
  orders with missing documents are still flagged — closing must
  not hide a document gap.
- **Output:** an Auffälligkeiten Excel workbook (findings with
  control, type, SE-Auftrag, application, Bearbeiter,
  Verantwortlicher, age/due date/aging bucket, expected vs. actual,
  severity, status, first_seen — plus a Summary sheet and a
  document-completeness matrix) and the same findings as JSON.
- **Re-check before closing:** with `--previous findings.json`, a
  previous Auffälligkeit becomes `verified` only if the fresh export
  shows the order closed **and** its documents complete. Otherwise
  it stays open with the reason. Nothing is blind-closed.
- **Qualitative triage (flag-only):** `--qualitative documents.csv`, `--qualitative-files manifest.csv` (real .pdf/.docx/.xlsx/.txt/.md files) or `--qualitative-dir DIR` (files named `SE-12345__Architektur.pdf`)
  pre-checks document extracts for template signals (empty, missing
  required sections, placeholder text, missing approval section) and
  flags them **"human review required"**. It never auto-passes a
  document and never judges content — a human opens the document
  and decides. Quantitative checks can be automated; qualitative
  judgement stays with the human.

Expected export columns (German or English spellings are accepted):
`SE-Auftragsnummer`/`id`, `Anwendung`/`application`,
`Bearbeiter`/`assignee`, `Verantwortlicher`/`responsible`,
`Erstelldatum`/`created` (YYYY-MM-DD or DD.MM.YYYY),
`Status`/`status`, and documents either as a `Dokumente`/`documents`
list column (`;`-separated) or one column per required document
(`ja`/`yes`/`x`/`vorhanden`). Optional: `Kontrolle`/`control`,
`Kontrolldatum`/`control_date`. Unknown/empty status counts as not
closed. This tool does **not** connect to Octane or any workflow
system and claims no real export format — the demo export is
synthetic (fictional company, invented names/applications).

```bash
# Synthetic demo: seeded population model (~800/month for a year),
# export slice = open backlog + recent closures (2,356 rows),
# findings emerge from the model, not planted blocks
python demo/generate_se_demo.py
se-control se-auftraege demo/se-auftraege-export.csv se-rules.yaml \
  --as-of 2026-12-11 \
  --excel demo/auffaelligkeiten.xlsx --json demo/auffaelligkeiten.json
# -> FAIL — 429 open Auffaelligkeit(en) ... (exit 1)

# Optional flag-only qualitative triage: real demo files first
python demo/generate_demo_documents.py
se-control se-auftraege demo/se-auftraege-export.csv se-rules.yaml \
  --as-of 2026-12-11 --qualitative-dir demo/documents \
  --json demo/auffaelligkeiten-qualitative-files.json
# -> 434 open (429 quantitative + 5 document flags of 10 files)
# Or flag-only triage on synthetic text extracts
se-control se-auftraege demo/se-auftraege-export.csv se-rules.yaml \
  --as-of 2026-12-11 --qualitative demo/qualitative-documents.csv \
  --json demo/auffaelligkeiten-qualitative.json

# Re-check previous findings against a fresh export (never blind-close;
# here the same demo export stands in for the fresh one, so all stay open)
se-control se-auftraege demo/se-auftraege-export.csv se-rules.yaml \
  --as-of 2026-12-11 --previous demo/auffaelligkeiten.json \
  --excel demo/verified.xlsx --json demo/verified.json
```

## Secondary module — workbook formula control (legacy, posting context)

Demo workbooks are in `demo/` (generated by `demo/generate_demo.py`):

```bash
se-control demo/clean.xlsx rules.yaml
# -> PASS, exit 0
se-control demo/broken.xlsx rules.yaml --out demo/findings-broken.md
# -> 5 finding(s), exit 1
```

### Rule types

| Rule | Checks |
| --- | --- |
| `totals_tie` | Total cell equals the sum of a range (with tolerance) |
| `no_error` | No Excel error values (`#DIV/0!`, `#REF!`, …) in a range |
| `range_bound` | Values inside a min/max range |
| `approval_present` | Required approval cell is filled (four-eyes principle) |
| `no_hardcode` | Cells in a formula range really contain formulas |
| `completeness` | Required cells are not empty |

New rule = new entry in `rules.yaml`. See [`docs/controls.md`](docs/controls.md).

## Tests

```bash
.venv/bin/python -m pytest -q
# 117 passed
```

Tests cover every rule (pass + fail), CLI exit codes, the read-only
guarantee (SHA-256 of the input before/after), decoys that must not be
flagged, and malformed YAML. SE-Auftrag tests cover the exact
3-month boundary, missing documents, closed-complete decoys,
re-check verified vs. not verified, Excel columns/summary,
qualitative triage flags (never auto-pass), duplicate-ID and
formula-injection guards, and the seeded demo model (independent
expected count = tool count, findings rate in a 5-20% sanity band).
Full plan: [`docs/testing.md`](docs/testing.md).

## Security note

Workbooks are untrusted input and are treated as **data**: formulas are
read as text and evaluated by a tiny built-in evaluator — never executed,
macros never run. No network calls, no credentials, no secrets anywhere.
Full threat model: [`docs/security.md`](docs/security.md).

## Project layout

```
se-prozess-compliance-control/
├── src/se_control/   # CLI, rule loader, workbook reader, engine, reporters
│   ├── cli.py            # se-control entry point, exit codes 0/1/2
│   ├── rules.py          # YAML rule loading + strict validation
│   ├── workbook.py       # read-only .xlsx access, formula resolution
│   ├── evaluator.py      # minimal, safe formula evaluation (SUM, arithmetic)
│   ├── engine.py         # one checker per rule type -> findings
│   ├── report.py         # Markdown + JSON reporters
│   ├── documents.py      # open real document files, flag-only triage
│   ├── ai_triage.py      # AI provider interface + deterministic mock
│   ├── workflow.py       # end-to-end state machine, outbox/reply
│                         # tracking, 100-Auftrag simulation
│   └── se_auftraege.py   # SE-Auftrag ingest, quantitative checks,
│                         # re-check, qualitative triage, Excel output
├── rules.yaml            # workbook demo control rules
├── se-rules.yaml         # SE-Auftrag rules (age, required documents)
├── demo/                 # demo generators + workbooks/exports + reports
├── tests/                # pytest: 117 tests
├── docs/                 # phases, architecture, testing, decisions, controls, security, demo data
├── tools/                # architecture diagram generator (Pillow)
```

## Tools, DORA/ECB controls, AI + workflow

- Existing tool landscape (Octane, TIM Flow, SharePoint board,
  Outlook, Excel, team Python script, DekaGPT, Teams/Planner):
  [`docs/tools.md`](docs/tools.md)
- DORA + ECB/EZB (EBA distinguished) control mapping and the
  three new implemented controls (four-eyes, evidence freshness,
  ICT third-party register): [`docs/dora-ecb-controls.md`](docs/dora-ecb-controls.md),
  machine-readable [`controls-catalogue.yaml`](controls-catalogue.yaml)
- End-to-end automation beyond a script: deterministic rules +
  AI pre-check (mock provider in code, `--ai-triage mock`,
  flag-only, human decides) + TIM Flow primary / Jira proposal:
  [`docs/ai-and-workflow.md`](docs/ai-and-workflow.md)
- Full data-flow loop (quantitative -> finding -> email/reply
  tracking -> re-check -> qualitative vs. rulebook -> human
  decision -> verified close), state machine in code, 100-Auftrag
  worked example: [`docs/data-flow.md`](docs/data-flow.md)

```bash
se-control workflow-demo --rules se-rules.yaml
# 100 synthetic Aufträge: 73 quant-ok / 27 findings -> reminder loop
# -> re-check -> qualitative -> human; final 88 abgeschlossen,
# 12 eskaliert. Sends nothing, connects to nothing.
```

```bash
se-control se-auftraege demo/se-auftraege-export.csv se-rules.yaml \
  --as-of 2026-12-11 --qualitative demo/qualitative-documents.csv \
  --ai-triage mock --json demo/auffaelligkeiten-ai.json
# -> 443 open (429 quantitative + qualitative + AI pre-check flags)
```

## Development workflow — Muse, Copilot, Kiro (build tools only)

Kiro and Copilot are tools this project is built *with* — they
are **not** components of the compliance system, do not appear
in the architecture diagram, and the system design needs neither.

This project is built/reviewed through three routes; all three must
follow the same guardrails (flag-only qualitative, human decides,
synthetic data only, counts in sync — see `.kiro/steering/`):

1. **Muse** — architecture, senior review, implementation and
   testing in the owner's Muse workspace.
2. **GitHub Copilot in VS Code** — second reviewer with the exact
   prompts in [`docs/testing.md`](docs/testing.md) (Copilot Student;
   its output is a review aid, not proof).
3. **Kiro agent** — spec-driven development. Open this folder in
   Kiro; it reads the steering files in `.kiro/steering/`
   (`product.md`, `tech.md`, `structure.md`) for project context and
   the spec in `.kiro/specs/se-prozess-compliance-control/`
   (`requirements.md` with EARS acceptance criteria, `design.md`,
   `tasks.md`). Review each spec stage, then run tasks one at a time
   from `tasks.md` and check the diff + tests after each task.

## Documentation and project notes

The daily operating rhythm (07:00 run, 12/13:00 re-check, tracking
board) is documented in [`docs/daily-rhythm.md`](docs/daily-rhythm.md).

**Renamed 12 Dec 2026.** Formerly "Excel Control Automation"
(`excel-control-automation`), which sounded like a formula
tool; the owner chose **SE-Prozess Compliance Control**
(`se-prozess-compliance-control`, CLI `se-control`;
`control-check` kept as a deprecated alias). Name options and
the tools-communication chart are in
[`docs/tools-communication.md`](docs/tools-communication.md).

Requirements engineering:
[`docs/requirements-engineering.md`](docs/requirements-engineering.md) ·
Parts (separate, connected):
[overview](docs/parts/00-overview.md) ·
[01 quantitative](docs/parts/01-quantitative.md) ·
[02 qualitative (3 sections)](docs/parts/02-qualitative.md) ·
[03 finding loop](docs/parts/03-finding-loop.md) ·
[04 rules/rulebook](docs/parts/04-rules-rulebook.md) ·
Design from scratch: [`docs/design-from-scratch.md`](docs/design-from-scratch.md) ·
Phases: [`docs/phases.md`](docs/phases.md) ·
Details: [`docs/architecture.md`](docs/architecture.md) ·
Data flow: [`docs/data-flow.md`](docs/data-flow.md) ·
Tools communication + name suggestions:
[`docs/tools-communication.md`](docs/tools-communication.md) ·
Transcript audit: [`docs/transcript-audit.md`](docs/transcript-audit.md) ·
Testing: [`docs/testing.md`](docs/testing.md) ·
TIM Flow design: [`docs/tim-flow-integration.md`](docs/tim-flow-integration.md) ·
Decisions: [`docs/decisions.md`](docs/decisions.md) ·
Control catalog: [`docs/controls.md`](docs/controls.md) ·
Security: [`docs/security.md`](docs/security.md) ·
Demo data: [`docs/demo-data.md`](docs/demo-data.md) ·
Java option + deployment: [`docs/java-and-deployment.md`](docs/java-and-deployment.md)  
Daily rhythm (07:00 run, 12/13:00 re-check, tracking board): [`docs/daily-rhythm.md`](docs/daily-rhythm.md)
