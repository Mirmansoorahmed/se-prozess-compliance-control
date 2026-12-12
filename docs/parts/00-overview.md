# Parts overview — separate parts, one connected system

Written 12 Dec 2026. Owner direction: every part separate,
connected but separate. Requirements first:
[`../requirements-engineering.md`](../requirements-engineering.md).
Design of record: [`../design-from-scratch.md`](../design-from-scratch.md).
Evidence: [`../transcript-audit.md`](../transcript-audit.md).

![Parts map](00-overview.svg)

## End goal: compliance

Fachbereiche build and maintain applications. Every change
opens an SE-Auftrag in Octane (~800/month), documents are
uploaded and the order is closed — within **3 calendar
months**, or it becomes an Auffälligkeit. The Kontrolleinheit
checks the SE-Prozess rulebook (~88 pages, DORA + EZB + ISM +
internal Vorgaben, updated 2x/year): quantitative 4x/year,
qualitative 2x/year with a human looking into documents.
Automation pre-checks and flags; the human decides; nothing
closes blind.

## The parts

| Part | Question it answers | Diagram |
| --- | --- | --- |
| [01 Quantitative](01-quantitative.md) | Documents uploaded? Order closed in 3 months? Four-eyes? | `01-quantitative.svg` |
| [02 Qualitative](02-qualitative.md) | Is the document real content or empty paper? (3 sections: proof, how it works, API communication) | `02-qualitative.svg` |
| [03 Finding loop](03-finding-loop.md) | How does an Auffälligkeit get reminded, answered, re-checked, closed? | `03-finding-loop.svg` |
| [04 Rules + rulebook](04-rules-rulebook.md) | Where do controls come from and how are they matched? | `04-rules-rulebook.svg` |

## How the parts connect

One shared **findings store + state machine** (Excel + JSON,
stable IDs) connects everything. Part 04 supplies the
catalogue (quantitative rules + qualitative template).
Part 01 writes findings; quant-ok documents may go to
Part 02; Part 02 writes flags as findings; Part 03 loops
every finding through reminder, reply, fresh-data re-check
and human decision. Closed requires human accept **and**
fresh-data verify, then an evidence pack is kept for
EZB/audit. Escalation goes to a human owner, never to a
silent drop.

Solid boxes = in code today. Dashed = planned adapter
(TIM task, Octane REST API, real DekaGPT provider). Green =
rules layer. Purple = shared store. Kiro/Copilot are build
tools only, not system parts. Project name is still pending
owner choice; nothing is renamed.
