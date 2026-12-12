# Documentation index — SE-Prozess Compliance Control

> Fictional lab project, synthetic data only. No real bank data,
> no production use. The ~88-page SE-Prozess rulebook is not in
> this repository; rulebook matching is designed, not claimed.

## Architecture diagrams

All diagrams are SVG and render directly on GitHub.

**Design from scratch — compliance-first architecture**
([design-from-scratch.md](design-from-scratch.md))

![Design from scratch architecture](design-architecture.svg)

**System architecture** ([architecture.md](architecture.md))

![System architecture](architecture.svg)

**End-to-end data flow — finding loop** ([data-flow.md](data-flow.md))

![End-to-end data flow](data-flow.svg)

**Tools and communication**
([tools-communication.md](tools-communication.md))

![Tools and communication](tools-communication.svg)

**Parts overview** ([parts/00-overview.md](parts/00-overview.md))

![Parts overview](parts/00-overview.svg)

**Part 01 — quantitative control**
([parts/01-quantitative.md](parts/01-quantitative.md))

![Part 01 quantitative control](parts/01-quantitative.svg)

**Part 02 — qualitative control, flag-only**
([parts/02-qualitative.md](parts/02-qualitative.md))

![Part 02 qualitative control](parts/02-qualitative.svg)

**Part 03 — finding loop**
([parts/03-finding-loop.md](parts/03-finding-loop.md))

![Part 03 finding loop](parts/03-finding-loop.svg)

**Part 04 — rules and rulebook matching**
([parts/04-rules-rulebook.md](parts/04-rules-rulebook.md))

![Part 04 rules and rulebook](parts/04-rules-rulebook.svg)

**Deployment** ([java-and-deployment.md](java-and-deployment.md))

![Deployment](deployment.svg)

Daily operating rhythm (07:00 run, 12/13:00 re-check, tracking
board): [daily-rhythm.md](daily-rhythm.md) — documented as text,
no separate diagram.

## Design and requirements

- [Design from scratch](design-from-scratch.md) — design of record:
  rules first, five basic control examples, architecture, phases.
- [Requirements engineering](requirements-engineering.md) —
  stakeholders, functional/non-functional requirements, traceability.
- [Architecture](architecture.md)
- [Data flow](data-flow.md) — end-to-end loop and state machine.
- [Parts overview](parts/00-overview.md) ·
  [01 quantitative](parts/01-quantitative.md) ·
  [02 qualitative](parts/02-qualitative.md) ·
  [03 finding loop](parts/03-finding-loop.md) ·
  [04 rules/rulebook](parts/04-rules-rulebook.md)
- [Phases](phases.md)
- [Decisions](decisions.md)
- [Senior review](senior-review.md)

## Controls, rules and tools

- [Controls](controls.md)
- [DORA/ECB controls](dora-ecb-controls.md) and the machine-readable
  catalogue [`../controls-catalogue.yaml`](../controls-catalogue.yaml)
- [SE-Prozess and Octane](se-prozess-and-octane.md)
- [Tools](tools.md) — existing tool landscape
- [Tools and communication](tools-communication.md)
- [TIM Flow integration](tim-flow-integration.md) — design only
- [AI and workflow](ai-and-workflow.md) — deterministic rules,
  flag-only AI pre-check (mock in code), human decides
- [IDV controls and libraries](idv-controls-and-libraries.md)
- [Transcript audit](transcript-audit.md) — source evidence,
  timestamped

## Running and operating

- [Local run guide](demo-tutorial.md)
- [Demo data](demo-data.md) — synthetic population model
- [Daily rhythm](daily-rhythm.md)
- [Java option and deployment](java-and-deployment.md)
- [Testing](testing.md)
- [Security](security.md)
