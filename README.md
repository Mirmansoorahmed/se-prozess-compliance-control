# SE-Prozess Compliance Control — `se-control`

> **FICTIONAL LAB PROJECT — synthetic data only.**
> The company in the demo data, "RheinMain Wertpapierhaus GmbH", is invented.
> There are no real users, no real bank data, and no production use.
> The ~88-page SE-Prozess rulebook is not in this repository.

## The story — what we are doing

Business units (Fachbereiche) build and maintain software. Every
change needs a software-development order (SE-Auftrag) with required
documents — architecture, security, test concept, approval — uploaded
and the order closed on time. At ~800 SE-Aufträge per month nobody
can check that by hand, so a control unit (Kontrolleinheit) checks
compliance with the rulebook: an ~88-page SE-Prozess bundling
DORA + EZB + ISM + internal Vorgaben (what was actually said in the
interview that prompted this project, timestamped, is in
[`docs/transcript-audit.md`](docs/transcript-audit.md)).

This project is that compliance control, in two parts:

- **Quantitative check (4x/year, deterministic):** are the required
  documents uploaded, and is the order closed within 3 months?
  Missing documents, overdue orders, self-approval and stale
  evidence each become an **Auffälligkeit** (finding) with owner,
  due date and severity.
- **Qualitative check (2x/year, flag-only):** the real documents
  are opened and pre-checked — empty file, missing sections,
  placeholder text, missing approval. The tool only flags for
  human judgement; it never auto-passes and never decides.

Findings are tracked through reminders and replies and are closed
only after a human accepts **and** a fresh export verifies the fix —
never blind. The human decides; the tool does the checking,
tracking and evidence.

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
.venv/bin/python -m pytest -q   # 117 passed
```

## How it works

```text
Rules layer:   DORA + EZB/ECB + ISM + internal Vorgaben
               -> SE-Prozess rulebook (~88 pages, versioned,
                  not in this repo)
               -> control catalogue (controls-catalogue.yaml)
               -> quantitative rules + qualitative template
                  (se-rules.yaml)

Data in:       Octane export today (CSV/Excel, read-only);
               Octane API adapter is designed, not built.
               German/English headers are mapped tolerantly.

Quantitative:  deterministic Python rules — documents uploaded?
               order open longer than 3 calendar months?
               four-eyes (approver != builder)? evidence fresh?
               ICT provider in the register?
               Every hit becomes an Auffälligkeit (Excel + JSON).

Finding loop:  finding -> task/reminder draft (a human approves
               and sends; the tool never sends email) -> reply
               tracking -> 14-day reminder timer -> fresh
               re-check -> human decision -> verified close
               or escalation. Daily rhythm: 07:00 run so the
               tracking board is ready when the team arrives,
               12:00/13:00 re-check after replies and uploads
               (docs/daily-rhythm.md).

Qualitative:   real document files (.pdf/.docx/.xlsx/.txt/.md)
               are opened and checked for template signals —
               required sections Ziel/Architektur/Sicherheit/
               Test/Freigabe, placeholders, empty or scanned
               files. Flag-only with evidence; a human opens
               the document and decides. AI triage in code is
               a deterministic mock behind a provider interface;
               a real model would run inside the bank, approved
               by the team (docs/ai-and-workflow.md).
```

Honest limits: lab project, synthetic data, no Octane/TIM
connection, no real export format claimed. Document-due timing,
template sections, reminder timers and the rulebook version are
assumptions to confirm with the owning team. TIM/Jira workflow,
the Octane API adapter and a real AI provider are designed in
`docs/`, not built.

### Run the checks yourself

```bash
# Synthetic export: seeded population model (~800/month for a year),
# export slice = open backlog + recent closures (2,356 rows)
python demo/generate_se_demo.py
se-control se-auftraege demo/se-auftraege-export.csv se-rules.yaml \
  --as-of 2026-12-11 \
  --excel demo/auffaelligkeiten.xlsx --json demo/auffaelligkeiten.json
# -> FAIL — 429 open Auffaelligkeit(en) ... (exit 1)

# Qualitative triage on real demo document files (flag-only)
python demo/generate_demo_documents.py
se-control se-auftraege demo/se-auftraege-export.csv se-rules.yaml \
  --as-of 2026-12-11 --qualitative-dir demo/documents \
  --json demo/auffaelligkeiten-qualitative-files.json
# -> 434 open (429 quantitative + 5 document flags of 10 files)

# Re-check previous findings against a fresh export (never blind-close)
se-control se-auftraege demo/se-auftraege-export.csv se-rules.yaml \
  --as-of 2026-12-11 --previous demo/auffaelligkeiten.json \
  --excel demo/verified.xlsx --json demo/verified.json

# 100-order finding-loop simulation (sends nothing, connects to nothing)
se-control workflow-demo --rules se-rules.yaml
# -> 88 abgeschlossen, 12 eskaliert
```

Expected export columns (German or English spellings accepted):
`SE-Auftragsnummer`/`id`, `Anwendung`/`application`,
`Bearbeiter`/`assignee`, `Verantwortlicher`/`responsible`,
`Erstelldatum`/`created`, `Status`/`status`, documents as a
`Dokumente`/`documents` list column or one column per required
document. Exit codes: 0 = no findings, 1 = findings, 2 = error.

## Architecture diagrams

All diagrams are SVG and render directly on GitHub. A linked index
of every document and diagram is in
[`docs/README.md`](docs/README.md). Design of record:
[`docs/design-from-scratch.md`](docs/design-from-scratch.md).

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

## File structure — what every file does

### Root

| File | What it does |
| --- | --- |
| `README.md` | This file: story, quickstart, how it works, diagrams, file structure. |
| `se-rules.yaml` | The compliance rules the tool runs: 3-month age limit, required documents, qualitative template sections/placeholders, four-eyes, evidence freshness, ICT register, reminder timers. A new threshold is a change here, not in code. |
| `controls-catalogue.yaml` | Machine-readable control catalogue (13 controls) mapping DORA/EZB/ISM/internal obligations to checks; marks which are implemented in code and which are catalogue-only. |
| `rules.yaml` | Rule definitions for the internal workbook-checking module (see `src/se_control/engine.py`); not part of the compliance story above. |
| `pyproject.toml` | Package definition: name, dependencies (openpyxl, PyYAML, pypdf), `se-control` CLI entry point, pytest/ruff settings. |
| `requirements.txt` | Plain dependency list for installs without the package metadata. |
| `CHANGELOG.md` | Dated history of what changed in the project and why. |
| `CONTRIBUTING.md` | How to work on the project: guardrails, tests, synthetic data only. |
| `LICENSE` | MIT licence. |
| `.gitignore` | Keeps virtual environments, caches and generated binaries out of version control. |
| `.github/workflows/ci.yml` | CI: installs the package and runs the test suite on every push. |

### `src/se_control/` — the code

| File | What it does |
| --- | --- |
| `__init__.py` | Package marker and short description; inputs are opened read-only and never modified. |
| `cli.py` | The `se-control` command line: `se-auftraege` check, `workflow-demo` simulation, exit codes 0/1/2. |
| `se_auftraege.py` | Core compliance engine: export ingest with German/English header mapping, quantitative checks (age, documents, four-eyes, evidence, register), re-check before closing, qualitative triage, findings Excel/JSON output. |
| `documents.py` | Opens real document files (.pdf via pypdf, .docx, .xlsx, .txt/.md) for qualitative triage: pages, text, required sections, placeholders. Macros/formulas never execute; unreadable files become human-review flags, never passes. |
| `workflow.py` | Finding lifecycle state machine: reminder drafts, approval/sent/reply tracking, 14-day timer, escalation, verified close, evidence pack, 100-order simulation. Never sends email. |
| `ai_triage.py` | AI provider interface for qualitative pre-checks plus a deterministic mock provider. No network, no API keys; every result requires human review. |
| `rules.py` | Strict YAML rule loading and validation for the internal workbook module; a typo in a rule file fails loudly. |
| `engine.py` | Runs workbook rules and returns findings (internal module, not the compliance control). |
| `workbook.py` | Read-only .xlsx access with openpyxl (internal module). |
| `evaluator.py` | Minimal safe formula evaluation — formulas are treated as data, never executed (internal module). |
| `report.py` | Markdown and JSON reporters for workbook findings (internal module). |

### `demo/` — synthetic data and the local run

| File | What it does |
| --- | --- |
| `run-demo.bat` / `run-demo.ps1` / `run-demo.sh` | One-command local run for Windows / PowerShell / Linux-macOS: sets up the environment, runs the demo, opens the report. |
| `run_demo.py` | Demo orchestrator: generates data, runs quantitative + qualitative + loop simulation, writes findings and the HTML report. |
| `generate_se_demo.py` | Seeded synthetic SE-Auftrag population (~800/month for a year, fictional company); findings emerge from the model, not planted blocks. |
| `generate_demo_documents.py` | Creates 10 fictional real document files (PDF/DOCX/TXT/XLSX) for qualitative triage. |
| `generate_demo.py` | Creates the two demo workbooks for the internal workbook module. |
| `se-auftraege-export.csv` | Generated synthetic export slice (2,356 rows) the quantitative check runs on. |
| `qualitative-documents.csv` | Synthetic document text extracts for flag-only triage without real files. |
| `documents/` + `documents-manifest.csv` | The 10 generated demo documents and the manifest that maps each file to its SE-Auftrag. |
| `edge-cases.csv` | Small hand-written export with boundary cases (exact 3-month date, closed with missing documents, unknown status). |
| `auffaelligkeiten*.json` / `auffaelligkeiten.xlsx` | Generated findings from the demo runs (quantitative, qualitative, AI-mock variants). |
| `workflow-simulation.json` | Generated result of the 100-order finding-loop simulation. |
| `clean.xlsx` / `broken.xlsx`, `findings-*.md/.json` | Demo workbooks and their reports for the internal workbook module. |
| `output/` | Output of `run_demo.py`: HTML report, findings Excel/JSON, workflow simulation. Regenerated on every run. |

### `docs/` — design, evidence and plans

| File | What it does |
| --- | --- |
| `README.md` | Documentation index: every document and diagram in one place. |
| `design-from-scratch.md` | Design of record: rules first, five basic control examples, architecture, data flow, phases, production plan, open questions. |
| `requirements-engineering.md` | Stakeholders, functional/non-functional requirements, traceability requirement → part → control/test. |
| `architecture.md` | System architecture in text: components, boundaries, what exists vs. planned. |
| `data-flow.md` | End-to-end loop: ingest → quantitative → finding → reminder/reply → re-check → qualitative → human decision → verified close. |
| `daily-rhythm.md` | Daily operating rhythm: 07:00 run, follow-up during the day, 12:00/13:00 re-check, tracking board. |
| `parts/00-overview.md` … `parts/04-rules-rulebook.md` | The system in separate, connected parts: overview, quantitative, qualitative (proof / how / API), finding loop, rules and rulebook matching. Each with its own diagram. |
| `transcript-audit.md` | What the interview actually said, timestamped — separates evidence from inference and research. |
| `tools.md` | Inventory of the tools mentioned in the interview (Octane, TIM, SharePoint, Outlook, Excel, DekaGPT…) and what is known about each. |
| `tools-communication.md` | How the tools exchange data, plus the project name choice. |
| `se-prozess-and-octane.md` | The ~88-page rulebook and Octane: what is known, what is not, API data path. |
| `dora-ecb-controls.md` | DORA + ECB/EZB control mapping (EBA distinguished), source-cited; basis for `controls-catalogue.yaml`. |
| `controls.md` | Control catalogue in text form. |
| `ai-and-workflow.md` | Deterministic rules + AI pre-check + workflow design, guardrails, human decides. |
| `tim-flow-integration.md` | TIM Flow adapter design (planned, not built): one task per finding, idempotency, reminders. |
| `java-and-deployment.md` | Java option and deployment design: inside the bank, test/UAT before production, roles and approvals. |
| `phases.md` | Build phases 0–7, from export-based pilot to API and AI pilot. |
| `testing.md` | Testing plan and how the demo counts are verified independently. |
| `security.md` | Threat model: untrusted input treated as data, no network, no secrets, size/traversal guards. |
| `senior-review.md` | Senior architecture review rounds: findings, fixes, regression tests. |
| `decisions.md` | Architecture decision records (ADRs). |
| `demo-data.md` | How the synthetic demo data model works and why the counts are what they are. |
| `demo-tutorial.md` | Local setup, troubleshooting and spoken demo scripts. |
| `idv-controls-and-libraries.md` | Background notes on IDV controls and libraries. |
| `*.svg` (and generated `*.png`) | The architecture diagrams embedded above; SVG renders on GitHub, PNG is generated locally by `tools/`. |

### `tests/` — 117 tests

| File | What it covers |
| --- | --- |
| `conftest.py` | Makes `src/` and `demo/` importable without installation. |
| `test_se_auftraege.py` | Quantitative checks, exact 3-month boundary, missing documents, re-check verified/not verified, Excel output, demo model counts. |
| `test_documents.py` | Real document-file triage: PDF/DOCX/XLSX/TXT, flag-only, unreadable files. |
| `test_workflow.py` | State-machine guards, reminder/reply tracking, escalation, 100-order simulation. |
| `test_dora_controls_ai.py` | DORA-derived controls (four-eyes, evidence, register) and AI-mock guardrails. |
| `test_senior_review_fixes.py` | Regression tests for the senior-review silent-failure fixes. |
| `test_demo.py` | Demo runner builds the HTML report from real-shaped results. |
| `test_cli.py` | CLI exit codes, reports, read-only guarantee. |
| `test_engine.py` / `test_evaluator.py` / `test_rules.py` | Internal workbook module: engine, formula evaluator, rule validation. |

### `tools/` — diagram generators

| File | What it does |
| --- | --- |
| `make_design_diagram.py` | Draws `docs/design-architecture.svg/.png` (rules layer on top). |
| `make_architecture_diagram.py` | Draws `docs/architecture.svg/.png` from the code inventory. |
| `make_data_flow_diagram.py` | Draws `docs/data-flow.svg/.png`, the end-to-end loop. |
| `make_tools_communication_diagram.py` | Draws `docs/tools-communication.svg/.png`. |
| `make_parts_diagrams.py` | Draws the five `docs/parts/*.svg/.png` part diagrams. |
| `make_deployment_diagram.py` | Draws `docs/deployment.svg/.png`. |

### `.kiro/` — build-tool context (not part of the system)

| File | What it does |
| --- | --- |
| `steering/product.md`, `steering/tech.md`, `steering/structure.md` | Project context for the Kiro build tool: product, technology, structure. |
| `specs/se-prozess-compliance-control/requirements.md` | Spec requirements with EARS acceptance criteria. |
| `specs/se-prozess-compliance-control/design.md` | Spec design derived from the requirements. |
| `specs/se-prozess-compliance-control/tasks.md` | Spec task list, run one at a time with diff + test checks. |

Kiro and Copilot are tools this project is built *with* — they are
not components of the compliance system and do not appear in the
architecture.

## Tests and security

```bash
.venv/bin/python -m pytest -q
# 117 passed
```

Tests cover the exact 3-month boundary, missing documents,
closed-complete decoys, re-check verified vs. not verified,
qualitative flags (never auto-pass), duplicate-ID and
formula-injection guards, and the seeded demo model (independent
expected count = tool count). Full plan:
[`docs/testing.md`](docs/testing.md).

Inputs are untrusted and treated as **data**: files are opened
read-only, macros and formulas never execute, external links are
never followed, size and path-traversal guards apply, and there
are no network calls, credentials or secrets anywhere. Full threat
model: [`docs/security.md`](docs/security.md).

## Project notes

**Renamed 12 Dec 2026.** Formerly "Excel Control Automation",
which sounded like a formula tool; the owner chose
**SE-Prozess Compliance Control** (CLI `se-control`;
`control-check` kept as a deprecated alias).
