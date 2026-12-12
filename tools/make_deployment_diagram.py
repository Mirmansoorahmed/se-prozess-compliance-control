"""Draw docs/deployment.svg + .png — Java option + deployment.

Design only: dev -> CI -> test/UAT -> approval -> versioned
artefact -> production inside the bank boundary (scheduled wave
job, findings store, Octane/TIM/DekaGPT adapters planned),
users Kontrolleinheit/Houda, Bearbeiter, senior/Process Owner.
Solid = exists in lab today, dashed = planned adapter/prod.
Generic icons only, no vendor logos, no Kiro/workbook box.
Run: python tools/make_deployment_diagram.py (needs Pillow).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_parts_diagrams import (  # noqa: E402
    GOLD,
    PURPLE,
    arrow,
    box,
    draw_png,
    draw_svg,
)

ROOT = Path(__file__).resolve().parent.parent
COL = [60, 560, 1060, 1560]
SPEC = dict(
    title="Deployment - inside the bank, human approves",
    height=1280,
    bands=[
        (40, 292, 1940, 470,
         "PRODUCTION - inside bank boundary (planned, team owns it)"),
    ],
    boxes=[
        box(COL[0], 110, "Code + tests (lab)",
            "Python today, Java option; synthetic data only",
            "normal", "check"),
        box(COL[1], 110, "CI build",
            "tests, lint, security scan; versioned artefact",
            "planned", "list"),
        box(COL[2], 110, "Test / UAT",
            "synthetic + pilot sample; Kontrolleinheit checks",
            "planned", "doc"),
        box(COL[3], 110, "Approval + artefact",
            "senior / Process Owner sign-off; rollback ready",
            "planned", "archive"),
        box(COL[0], 360, "Octane SE-Auftraege",
            "~800/month; export today, REST API planned",
            "normal", "db"),
        box(COL[1], 360, "Scheduled wave job",
            "quant 4x/yr, qual 2x/yr; deterministic rules",
            "planned", "check"),
        box(COL[2], 360, "Findings store",
            "stable IDs, state machine, decisions, audit log",
            "shared", "list"),
        box(COL[3], 360, "TIM task + reminder",
            "1 task/finding, 14 days; Outlook interim Q1",
            "planned", "bell"),
        box(COL[0], 560, "Document store",
            "real PDF/Word, read-only, inside bank",
            "normal", "doc"),
        box(COL[1], 560, "DekaGPT / AI triage",
            "internal model proposed; flag only, never pass",
            "planned", "doc"),
        box(COL[2], 560, "Monitoring + run report",
            "counts reconciled, exit 1 findings, exit 2 alert",
            "planned", "warning"),
        box(COL[3], 560, "Evidence pack",
            "input hash, rules/rulebook/tool versions",
            "normal", "archive"),
        box(COL[0], 820, "Kontrolleinheit / Houda",
            "reviews flags, decides accept or return",
            "normal", "person"),
        box(COL[1], 820, "Bearbeiter (Fachbereich)",
            "uploads documents, replies, fixes in Octane",
            "normal", "person"),
        box(COL[2], 820, "Senior + Process Owner",
            "code/rulebook review, prod release approval",
            "normal", "person"),
        box(COL[3], 820, "Closed / escalated",
            "only human accept + fresh-data verify",
            "shared", "archive"),
    ],
    arrows=[
        arrow([(COL[0] + 360, 155), (COL[1], 155)], ["commit"],
              (490, 140)),
        arrow([(COL[1] + 360, 155), (COL[2], 155)], ["artefact"],
              (990, 140)),
        arrow([(COL[2] + 360, 155), (COL[3], 155)], ["UAT ok"],
              (1490, 140), GOLD),
        arrow([(1740, 240), (1740, 272), (740, 272), (740, 360)],
              ["promote same artefact"], (1240, 258), GOLD),
        arrow([(COL[0] + 360, 405), (COL[1], 405)],
              ["export / API"], (490, 390)),
        arrow([(COL[1] + 360, 405), (COL[2], 405)], ["findings"],
              (990, 390), PURPLE),
        arrow([(COL[2] + 360, 405), (COL[3], 405)],
              ["1 task/finding"], (1490, 390), GOLD),
        arrow([(COL[0] + 360, 605), (COL[1], 605)],
              ["document text,", "inside bank"], (490, 590)),
        arrow([(740, 560), (740, 525), (1150, 525), (1150, 490)],
              ["flag + evidence"], (950, 510), GOLD),
        arrow([(1330, 490), (1330, 560)], ["wave counts"],
              (1420, 525), PURPLE),
        arrow([(1420, 625), (1560, 625)], ["run report"],
              (1490, 610), PURPLE),
        arrow([(240, 820), (240, 780), (1150, 780), (1150, 690)],
              ["decision recorded in audit log"], (700, 800), PURPLE),
        arrow([(1740, 690), (1740, 820)],
              ["verified close"], (1830, 795), PURPLE),
    ],
    footer="Solid = in lab code today. Dashed = planned production/adapter. "
           "Bank data stays inside the bank; no external AI. "
           "Java is an option to decide with the team, not a rewrite done.",
)

if __name__ == "__main__":
    draw_png(SPEC, ROOT / "docs" / "deployment.png")
    draw_svg(SPEC, ROOT / "docs" / "deployment.svg")
    print("Wrote docs/deployment.png and .svg")
