# Part 04 — Rules and rulebook (where controls come from)

![Rules and rulebook](04-rules-rulebook.svg)

Requirements FR-R1..R4 in
[`../requirements-engineering.md`](../requirements-engineering.md).
This part feeds [Part 01](01-quantitative.md) quantitative
rules and [Part 02](02-qualitative.md) qualitative template.

## Rule sources, plainly

- **DORA is EU law** — Regulation (EU) 2022/2554: ICT risk
  management, incident reporting, resilience testing, ICT
  third-party risk. She gave **no concrete DORA example**;
  article mapping is our research, labelled (b).
- **EZB/ECB is Central Bank supervision**, not a second law
  book: the supervisor asks (EZB-Anfragen), the bank shows
  control evidence. ECB guides are supervisory expectations.
  EBA is not ECB and is never labelled Central Bank rules.
- **ISM + internal Vorgaben** were named by her and never
  explained. No meaning is invented.
- **SE-Prozess rulebook:** ~88 pages, versioned, updated
  2x/year. **Not in our possession** and not in this repo;
  she declined sharing the real control list/data.

## Matching: rulebook -> catalogue -> checks

1. Extract obligations: each becomes one catalogue entry —
   rulebook section + version, DORA/EZB/ISM/internal
   source, evidence required, quantitative or qualitative,
   automatable / flag-only / human-only, owner, frequency.
2. Encode what is checkable: quantitative obligations ->
   YAML thresholds/document lists (3-month rule, required
   documents, four-eyes, freshness); qualitative ->
   template section checklist (Ziel/Architektur/Sicherheit/
   Test/Freigabe). Judgement stays human-only, visible in
   the catalogue, not silently dropped.
3. Findings cite the rule: control ID + rulebook version
   today, section once the rulebook is available, so the
   Bearbeiter sees which rule and an auditor can re-perform.
4. Versioning 2x/year: diff old vs new catalogue, review
   YAML like code, re-run; old waves keep their recorded
   version. A rule change never rewrites history.

Until rulebook access exists: synthetic template only,
assumptions and team questions listed in
[`../requirements-engineering.md`](../requirements-engineering.md)
§8. Full catalogue: `../../controls-catalogue.yaml`;
mapping: [`../dora-ecb-controls.md`](../dora-ecb-controls.md).
