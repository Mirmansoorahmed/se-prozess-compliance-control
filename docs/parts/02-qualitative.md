# Part 02 — Qualitative check (2x/year, flag only)

![Qualitative](02-qualitative.svg)

Exactly **3 sections** inside qualitative, as requested:
A proof/evidence, B how it works (opens and checks),
C communication via API. Requirements FR-L1..L6 in
[`../requirements-engineering.md`](../requirements-engineering.md).
Template comes from [Part 04](04-rules-rulebook.md); flags
become findings in [Part 03](03-finding-loop.md).

Used in the qualitative wave **2x/year** — sample or full
per team decision. She was clear: a human must look into
the documents. Automation only pre-checks and flags.

## Section A — Proof / evidence: what the human gets

- **Template sections** checked: Ziel, Architektur,
  Sicherheit, Test, Freigabe (synthetic template until the
  real rulebook/template is available).
- **Flag + evidence:** what is missing, evidence quote +
  page, confidence. Verification takes seconds.
- **Rulebook citation:** rulebook version on every flag
  today; section citation once the rulebook is available.
- **Human decision record:** accept or return with reason,
  name and date, stored with the finding and evidence pack.
  This proof feeds EZB/audit evidence later.
- A clean document produces no flag **and still needs the
  human decision**. There is no auto-pass.

## Section B — How it works: opens the file and checks

1. **Document store:** real PDF/Word/Excel files, inside
   the bank, opened read-only. Macros never execute.
2. **Open + extract text:** PDF via pypdf, DOCX via
   zip/XML, XLSX cached values, TXT/MD. Scanned-image,
   encrypted, corrupt, unsupported or oversized files
   become a human-review flag — never a pass.
3. **Deterministic signals:** empty/near-empty, missing
   required sections, placeholder text (TBD/TODO/...),
   missing Freigabe/approval section, word count, pages.
4. **DekaGPT / AI triage:** provider interface with a
   deterministic mock today; a real internal model is
   proposed. Output is flag + evidence + confidence with
   `human_review_required` always. It never judges whether
   architecture/security content is correct, never
   auto-passes, auto-closes or sends anything.
5. **Human Kontrolleinheit** reads the flag and document,
   accepts or returns with a reason into Part 03.

## Section C — Communication via API (inside the bank)

- **Document metadata API (planned):** which documents
  exist per SE-Auftrag, type, uploaded date — enough for
  Part 01 without moving file content.
- **File fetch inside bank (planned):** content is fetched
  only for the qualitative wave, into the bank-internal
  store. Bank documents never go to external AI.
- **DekaGPT adapter (proposed):** one provider interface;
  unknowns to confirm — API vs chat UI, document upload
  allowed, data retention/logging, model version for the
  audit log, IT-security approval. No access is claimed.
- **Findings API + TIM update:** flag record -> shared
  findings store -> TIM task (planned); human decision
  recorded back the same way. RBAC (Kontrolleinheit
  decides, Bearbeiter sees own findings, auditors
  read-only) and an audit log (model, version, prompt
  version, input hash, result, decision) on every flag.
- **Fallback:** if AI/API is unavailable, deterministic
  signals still run; the wave never depends on AI uptime.

## Exists vs planned

Exists: local document opening, deterministic signals,
mock AI provider, flag records, demo 5 of 10 files flagged.
Planned/proposed: metadata/file APIs, real DekaGPT
provider, TIM update.
