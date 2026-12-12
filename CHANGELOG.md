# Changelog

## README story + file structure — 2026-12-12

- Removed the secondary workbook-module section from the README
  (code unchanged, no longer presented; no formula-tool impression).
- README now tells the story first (what we are doing: SE-Prozess
  compliance control, ~800 SE-Aufträge/month, quantitative 4x/year,
  qualitative 2x/year flag-only, human decides), then Quickstart,
  then how it works (rules layer DORA/EZB/ISM/internal -> rulebook
  -> YAML -> deterministic quantitative -> finding loop with daily
  rhythm -> qualitative file-open flag-only -> verified close),
  then all ten diagrams.
- New "File structure — what every file does" section covering
  root, `src/se_control/`, `demo/`, `docs/`, `tests/`, `tools/`
  and `.kiro/` (then removed from the README presentation:
  employer-facing README mentions no build tools; `.kiro/` files
  stay in the repo), checked against the actual files.

## README reorder — 2026-12-12

- Quickstart moved directly after the story (run locally + install),
  architecture diagrams next; daily-rhythm, renamed note and the
  detailed documentation link list moved to a closing
  "Documentation and project notes" section.

## README and documentation presentation — 2026-12-12

- README presented as the SE-Prozess Compliance Control project:
  neutral "Run locally" section, all ten architecture diagrams
  embedded as SVG (design from scratch, architecture, data flow,
  tools communication, parts 00–04, deployment).
- New `docs/README.md` documentation index linking every document
  and embedding every diagram. Daily rhythm is text-only.

## Demo-ready pack — 2026-12-12

- One-command local demo for Windows desktop/interview:
  `demo/run-demo.bat` (double-click), `demo/run-demo.ps1`,
  `demo/run-demo.sh`, orchestrator `demo/run_demo.py`.
  Synthetic data, no API keys, network only for first install.
  Runs quantitative (2,356 → 429), qualitative files (5 flags),
  100-order loop (88 closed / 12 escalated), writes findings
  Excel/JSON + HTML report `demo/output/demo-report.html`
  and opens it in the browser.
- `docs/demo-tutorial.md`: Windows setup, troubleshooting,
  spoken B2 German demo scripts for 10/15/20/30 minutes with
  Roman-Urdu notes, honest not-to-claim list.
- Verified clean-state run in a temp copy; 117 tests.

## Senior review round 2 + daily rhythm — 2026-12-12

- Rules inventory + AI status stated honestly: no real AI in
  code (mock triage only, no DekaGPT/Jev), deterministic quant.
- Fixes: verify re-runs fresh controls (no laundering four-eyes/
  evidence/register findings via closure; ai-triage human-only),
  strict YAML booleans, empty-list config fails loudly, document
  caps (docx DOCTYPE/XML, PDF pages/text, xlsx cells), AI finding
  ID dedup, workflow config type validation. 115 tests.
- `docs/daily-rhythm.md`: morning run before team arrives,
  midday 12:00/13:00 re-check, daily tracking board per
  Bearbeiter, follow-up email (human-approved) / Teams draft /
  TIM task, 14-day reminder timer with daily visibility.

## Java option + deployment design — 2026-12-12

- Owner asked: can Java be used (deterministic need), and how/
  where deployment would happen, team will see it.
- `docs/java-and-deployment.md`: deterministic as design
  property (no LLM in quantitative path, injected clock, YAML
  rules, stable IDs, idempotency, evidence hash), honest
  Java vs Python comparison, options A stay Python / B Java
  core + Python parsing / C full Java Spring Boot, recommendation
  to decide with team/senior before any rewrite, module mapping
  if Java chosen, deployment inside bank (container platform or
  internal VM/scheduler, dev/test/prod, CI/CD, vault secrets,
  service accounts, findings store, monitoring, rollback, UAT
  with Kontrolleinheit/Houda, pilot waves), roles.
- Deployment diagram `docs/deployment.svg` + `.png`
  (generator `tools/make_deployment_diagram.py`), viewed and
  label-checked. Design only; no code rewrite, no DekaBank
  stack/platform claimed.

## Renamed: SE-Prozess Compliance Control — 2026-12-12

- Owner chose **SE-Prozess Compliance Control** (formerly
  "Excel Control Automation", `excel-control-automation`).
- Package `excel_controls` -> `se_control`, CLI
  `control-check` -> `se-control` (`control-check` kept as a
  deprecated alias), pyproject name/description/keywords,
  README/docs/.kiro titles updated. Workbook formula module
  stays labelled secondary/legacy.
- GitHub repo rename to `se-prozess-compliance-control` is a
  Settings action for the owner (connector has no rename
  tool); old URLs redirect after the rename.

## Requirements engineering + bifurcated parts — 2026-12-12

- Owner direction: sit calmly, requirements engineering first,
  then planning, then fit to their infrastructure; every part
  separate, connected but separate.
- `docs/requirements-engineering.md`: stakeholders, goals,
  functional requirements (quantitative, qualitative 3 sections,
  finding loop, rules/rulebook, reporting/evidence) with
  traceability requirement -> part -> control/test,
  non-functional requirements (security, data protection,
  auditability, ~800/month performance, availability, retention,
  RBAC, usability), interview constraints (SharePoint ending,
  TIM planned, Outlook interim, Octane export/API, DekaGPT
  unknowns, rulebook not in possession, human decides),
  infrastructure fit analysis (their tools first; Jira secondary,
  external AI and workbook-formula rejected as main story),
  phased plan aligned to Q1 Outlook -> TIM -> Octane API,
  assumptions, open questions, acceptance criteria.
- `docs/parts/`: 00 overview parts map, 01 quantitative,
  02 qualitative with exactly 3 sections (A proof/evidence,
  B how it works/opens and checks, C communication via API),
  03 finding loop, 04 rules/rulebook — each with its own
  diagram (SVG + PNG, generator `tools/make_parts_diagrams.py`),
  connected through the shared findings store/state machine,
  compliance end goal and 3-month rule throughout. Diagrams
  rendered and visually verified full-size + crops.
- README + design-from-scratch index the requirements doc and
  parts. Name still pending owner choice, nothing renamed.
  No code/count change: 106 tests, demo 429/434/443.

## Tools-communication chart + name suggestions — 2026-12-12

- Owner correction: "Excel Control Automation" is the wrong
  name — it sounds like a file/formula tool; this is a
  compliance control. `docs/tools-communication.md`: ten name
  options (German/English, meaning, pros/cons, repo slug, CLI),
  recommendation SE-Prozess Compliance Control
  (`se-prozess-compliance-control`, CLI `se-control`), fallback
  Auffälligkeit Loop, rename plan (GitHub redirect, package/CLI
  rename with alias, link updates incl. thank-you email).
  Nothing renamed — owner chooses first.
- Separate chart `docs/tools-communication.svg` (+ PNG,
  generator `tools/make_tools_communication_diagram.py`):
  tools as nodes with generic icons, arrows labelled with what
  passes and in which format (SE-Auftrag list CSV/Excel today,
  REST planned; Auffälligkeit; 1 TIM task/finding planned;
  reminder human-approved; reply tracked; fresh-data re-check;
  document text inside bank; AI flag + evidence, never pass;
  human decision; evidence pack), how it catches (missing
  document, age >3 months, four-eyes; empty/template-mismatch
  flag-only), rules strip on top, no Kiro/workbook box.
  Rendered and visually verified full-size + crop.
- README + design-from-scratch link the chart and mark the
  name pending owner choice. No code/count change: 106 tests,
  demo 429/434/443.

## Rules layer, tools, rulebook matching, Octane API — 2026-12-12

- Owner correction: rules must be visible first. Diagram
  regenerated from scratch with a green rules layer on top
  (DORA + EZB/ECB + ISM + internal -> SE-Prozess rulebook
  ~88 pages versioned -> control catalogue YAML -> quantitative
  rules + qualitative template), generic tool icons per step
  (book/database/funnel/check/list/bell/envelope/document/
  person/archive/warning, no vendor logos), tool names in step
  labels (Octane, Python rules, Excel/JSON, SharePoint ->
  Outlook -> TIM, email, PDF/Word + DekaGPT/AI flag-only).
  Rendered and visually verified full-size + crops.
- `docs/design-from-scratch.md` new §0: which rules are which
  (DORA = EU law; EZB/ECB = Central Bank supervision and
  evidence requests, ECB cloud guide = supervisory expectation
  not new law; EBA != ECB; ISM unexplained), five basic control
  examples end to end (documents before closure, 3-month
  closure, four-eyes, template completeness, evidence
  freshness/register; interview vs regulation basis labelled),
  automating quantitative (deterministic) + qualitative
  (AI flag-only) in one findings loop, her tools first table
  (Octane, Python script, Excel, SharePoint ending -> Outlook
  Q1 -> TIM, DekaGPT, Teams/Planner; Jira proposal-only),
  88-page rulebook matching design (we do not have it;
  obligations -> catalogue -> YAML/template -> findings cite
  rulebook version/section; fictional-clause worked example),
  Octane API data path (public REST/paging/auth facts cited,
  DekaBank unknowns listed, export/API share one ingest).
- Kiro/Copilot clarified everywhere as build tools only, not
  system components (README, design §0.4/§9, diagram footer).
- No code/count change: 106 tests, demo 429/434/443.

## Scratch design + plan — 2026-12-12

- `docs/design-from-scratch.md`: complete compliance-first design
  of record — problem, principles, actors, domain model, control
  catalogue, system architecture, 100-Auftrag data-flow loop and
  state machine, phases 0–7 with entry/exit criteria, testing
  strategy, production plan, open questions for the team.
  Interview evidence / DORA-EZB research / proposal kept apart;
  she gave no concrete DORA example.
- `docs/design-architecture.svg/.png` (+ generator
  `tools/make_design_diagram.py`): scratch architecture diagram,
  compliance flow only, no workbook/formula box; rendered and
  visually verified, no overlap/clipping.
- README leads with the scratch design; `docs/phases.md` and
  `.kiro` spec tasks aligned to phases 0–7 (done vs planned
  honest). Workbook formula checker stays secondary/legacy,
  outside the main design. No code/count change: 106 tests,
  demo 429/434/443.

## Transcript audit + framing correction — 2026-12-12

- `docs/transcript-audit.md`: full timestamped audit. She described
  SE-Prozess compliance control (Fachbereiche build/maintain,
  ~800 SE-Aufträge/month, DORA/EZB/ISM/internal, quantitative
  4x/year, qualitative 2x/year, Auffälligkeit loop). She gave no
  concrete DORA example (incident reporting was Mir's example) and
  never mentioned formulas/workbook totals.
- README, architecture diagram/docs, data-flow and interview story
  now lead with compliance control; workbook formula checker demoted
  to secondary/legacy module from posting Excel/IDV context.
- No code/count change: implementation already matched the audit.


## End-to-end data-flow loop — 2026-12-12

- `docs/data-flow.md` + diagram (`docs/data-flow.svg/.png`): full
  loop quantitative -> finding -> task/email -> reply tracking ->
  re-check -> qualitative vs. rulebook -> human decision ->
  verified close, with 100-Auftrag worked example.
- `workflow.py`: state machine with guards (no close without human
  accept + verified re-check, no qualitative before quantitative
  pass without recorded override), outbox email/reply records
  (never sends), 14-day reminder timer, reminder/loop escalation,
  idempotent ingest, evidence pack with SHA-256, deterministic
  100-Auftrag simulation. CLI: `control-check workflow-demo`.
- Rulebook/template version (`qualitative.rulebook_version` in
  `se-rules.yaml`) recorded on every finding and evidence pack;
  workflow timers/limits under `workflow:` in the same YAML.
- Kiro steering/spec files (`.kiro/`) and fixed architecture
  diagram labels. 106 tests total.

## Senior review + document opening — 2026-12-11

- Independent senior review (`docs/senior-review.md`): verdict,
  Critical/High findings fixed with regression tests.
- Real document checker (`documents.py`): opens .pdf/.docx/.xlsx/
  .txt/.md, flag-only triage, scanned/encrypted/corrupt/oversized
  flagged for human review, never auto-pass. CLI
  `--qualitative-files` / `--qualitative-dir`; synthetic demo
  documents via `demo/generate_demo_documents.py` (5 of 10 flagged).
- Data-quality findings for unknown status / missing or future
  creation date; cancelled = terminal; verified findings are
  re-checked; deterministic CSV delimiter detection; cp1252
  fallback; document file-name matching; formula-cycle guard;
  size/zip-bomb guards.
- `docs/se-prozess-and-octane.md`: interview evidence vs public
  Octane facts vs assumptions to confirm.
- 79 tests total.


All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/);
versioning follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `control-check se-auftraege`: quantitative SE-Auftrag control over
  a CSV/Excel export (read-only, tolerant German/English headers) —
  age > configured months and missing required documents become
  Auffälligkeiten with Bearbeiter/Verantwortlicher/age/due date/
  aging bucket, written as an Excel workbook (findings + summary +
  document matrix) and JSON. Rules in `se-rules.yaml`.
- Re-check before closing (`--previous`): a finding is verified
  only when a fresh export shows the order closed and documents
  complete; otherwise it stays open with the reason.
- Qualitative triage (`--qualitative`): flag-only template
  pre-check (empty, missing sections, placeholder, missing approval
  section) — always "human review required", never auto-pass.
- Synthetic SE-Auftrag demo (`demo/generate_se_demo.py`): seeded
  population model (~800/month for a year, seasonality, workload
  clustering, document upload lag), export slice 2,347 rows,
  360 findings emerging from the model; boundary decoys in
  `demo/edge-cases.csv`.
- Phases plan (`docs/phases.md`), reworked architecture with
  diagram (`docs/architecture.md/.png/.svg`), testing plan with
  measured performance and UAT script (`docs/testing.md`).
- Document due-date rule (`document_due_months`, default 3):
  missing documents flag at closure or after the due date.
- Guards: duplicate SE-Auftrag IDs fail loudly; findings Excel
  neutralises formula injection. 65 tests total.

## [0.1.0] — 2026-12-11

### Added
- `control-check` CLI: checks an Excel workbook against declarative
  control rules in YAML, read-only, with Markdown + JSON findings reports
  and CI-friendly exit codes (0 = pass, 1 = findings, 2 = input error).
- Six rule types: `totals_tie`, `no_error`, `range_bound`,
  `approval_present`, `no_hardcode`, `completeness`.
- Minimal, safe formula evaluator (SUM/AVERAGE/COUNT, arithmetic);
  formulas are treated as data and never executed; macros never run.
- Strict rule validation: a malformed rule fails loudly before any check
  runs — a control is never silently skipped.
- Demo workbooks (clean + broken) with planted breaks and decoys,
  generated by `demo/generate_demo.py`. Fictional company, synthetic data.
- Documentation: architecture, control catalog, design decisions (ADRs),
  security threat model, IDV background.
- CI workflow (pytest + ruff, Python 3.10/3.12).
