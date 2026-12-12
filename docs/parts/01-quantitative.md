# Part 01 — Quantitative check (4x/year, deterministic)

![Quantitative](01-quantitative.svg)

Requirements: FR-Q1..Q7 in
[`../requirements-engineering.md`](../requirements-engineering.md).
Rules come from [Part 04](04-rules-rulebook.md); findings go
to [Part 03](03-finding-loop.md); quant-ok documents may go
to [Part 02](02-qualitative.md).

## How it works

1. **Octane -> ingest.** SE-Auftrag list (~800/month):
   order number, application, Bearbeiter, Verantwortlicher/
   Freigeber, created/closed dates, status, uploaded
   documents. Today CSV/Excel export; REST API planned.
   Ingest maps German/English headers, validates dates and
   status, deduplicates, and fails loudly (duplicate IDs,
   unknown status, missing creation date become data-quality
   findings, never silent skips).
2. **Python rules engine.** Deterministic checks from the
   YAML catalogue: required documents missing and due
   (Architektur, Sicherheit, Testkonzept, Freigabe),
   **age > 3 calendar months** (exactly 3 months = due that
   day, not overdue), four-eyes (Freigeber != Bearbeiter),
   stale security/backup evidence, ICT provider missing
   from the register. Same input -> same findings; an
   auditor can re-perform the wave.
3. **Findings store (shared).** Each hit is one
   Auffälligkeit: control, order, application, owner, due
   date, expected vs actual, severity, rulebook version,
   status. Excel + JSON.
4. **Loop.** TIM task + reminder (planned; SharePoint
   ending, Outlook interim), Bearbeiter fixes in Octane
   and replies, reply tracked, **fresh-data re-check**
   decides verified or still-missing loop. Detail:
   [Part 03](03-finding-loop.md).

## API communication (Octane)

She said a Schnittstelle/API is planned; today the export
list is the route. Public Octane REST facts and unknowns
are in [`../design-from-scratch.md`](../design-from-scratch.md)
§0.5. Adapter design: read-only service account/API key
from the bank secret store, metadata discovery of the
SE-Auftrag entity and fields, incremental pull by modified
date with `limit`/`offset` paging, attachment metadata
first (file content only for the qualitative wave),
normalise into the same model as the export. Contract
test: same data via export and API mock -> identical
findings. DekaBank unknowns (entity type, status values,
document storage, auth, rate limits) are questions for the
team, never guessed.

## Exists vs planned

Exists: export ingest, rules, findings, re-check, demo
2,356 rows -> 429 quantitative findings. Planned: Octane
REST adapter, TIM task sync.
