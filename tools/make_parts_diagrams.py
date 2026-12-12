"""Draw docs/parts/*.svg + .png — bifurcated design, separate parts.

User direction 12 Dec 2026: every part separate, connected but
separate. Five diagrams: overview parts map, quantitative,
qualitative (exactly 3 sections: A proof/evidence, B how it
works / opens and checks, C communication via API), finding
loop, rules/rulebook. Parts connect through one shared findings
store + state machine. Solid = in code today, dashed = planned
adapter (TIM task, Octane REST API, real DekaGPT provider),
green = rules layer. Generic icons only, no vendor logos.
No Kiro/Copilot box (build tools only), no workbook box (legacy).
Run: python tools/make_parts_diagrams.py (needs Pillow).
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_design_diagram import draw_icon_png, svg_icon, wrap  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "parts"
W = 2020
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
TITLE_F = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 34)
BOX_F = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 21)
SMALL_F = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans.ttf", 16)
LABEL_F = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 15)
BAND_F = ImageFont.truetype(f"{FONT_DIR}/DejaVuSans-Bold.ttf", 20)
COL = [60, 560, 1060, 1560]
BW, BH = 360, 130
STYLES = {
    "rules": ("#e8f3e8", "#3d6b3d"),
    "normal": ("#eaf1f8", "#35506b"),
    "planned": ("#fff7e6", "#b7791f"),
    "shared": ("#f0eaf8", "#5b4a7a"),
}
BLUE, GOLD, GREEN, PURPLE = "#5b7a99", "#b7791f", "#3d6b3d", "#5b4a7a"
FOOT = ("Solid = in code today.  Dashed = planned adapter.  "
        "Human decides, never blind-close, AI never auto-passes.")


def box(x, y, title, purpose, style="normal", icon="check", w=BW, h=BH):
    return (x, y, w, h, title, purpose, style, icon)


def arrow(points, label, xy, colour=BLUE):
    return (points, label, xy, colour)


# Each diagram: title, height, boxes, arrows, bands, footer
DIAGRAMS = {}

# ---------------------------------------------------------------- overview
R = [300, 610, 920]
DIAGRAMS["00-overview"] = dict(
    title="Parts map - separate parts, one connected system",
    height=1210,
    bands=[],
    boxes=[
        box(COL[0], 92, "RULES: DORA + EZB/ECB + ISM + internal",
            "-> SE-Prozess rulebook (~88 pages) -> catalogue YAML",
            "rules", "book", w=1900, h=92),
        box(COL[0], R[0], "Part 04: Rules + rulebook",
            "rule sources -> catalogue -> quant rules + qual template",
            "rules", "book"),
        box(COL[1], R[0], "Part 01: Quantitative",
            "Octane data -> Python rules -> findings, 4x/year",
            "normal", "check"),
        box(COL[2], R[0], "Part 02: Qualitative",
            "open document -> flag only -> human, 2x/year",
            "normal", "doc"),
        box(COL[3], R[0], "Part 03: Finding loop",
            "Auffaelligkeit -> reminder -> reply -> re-check",
            "normal", "bell"),
        box(COL[0], R[1], "Octane SE-Auftraege",
            "~800/month, export today, REST API planned",
            "normal", "db"),
        box(COL[1], R[1], "SHARED: findings store",
            "Excel + JSON, state machine, stable IDs, loops",
            "shared", "list", w=860),
        box(COL[3], R[1], "Human: Kontrolleinheit",
            "accept or return, owns the risk", "normal", "person"),
        box(COL[1], R[2], "Closed + evidence pack",
            "only human accept + fresh-data verify; 3-month rule "
            "checked, audit trail kept", "normal", "archive", w=860),
        box(COL[3], R[2], "Escalated",
            "no reply / loop limit, human owner", "normal", "warning"),
    ],
    arrows=[
        arrow([(740, 184), (740, R[0])], ["catalogue"], (800, 258),
              GREEN),
        arrow([(COL[0] + BW, R[0] + 45), (COL[1], R[0] + 45)],
              ["quant rules"], (490, R[0] + 45), GREEN),
        arrow([(COL[1] + BW, R[0] + 45), (COL[2], R[0] + 45)],
              ["quant ok ->", "documents"], (990, R[0] + 45)),
        arrow([(COL[2] + BW, R[0] + 45), (COL[3], R[0] + 45)],
              ["flags"], (1490, R[0] + 45), GOLD),
        arrow([(240, R[1]), (240, 520), (620, 520), (620, R[0] + BH)],
              ["orders to Part 01"], (430, 505)),
        arrow([(740, R[0] + BH), (740, R[1])],
              ["findings"], (800, 520), PURPLE),
        arrow([(1240, R[0] + BH), (1240, R[1])],
              ["flags"], (1300, 520), PURPLE),
        arrow([(1740, R[0] + BH), (1740, R[1])],
              ["loop state"], (1820, 520), PURPLE),

        arrow([(1420, R[1] + 45), (COL[3], R[1] + 45)],
              ["decision"], (1490, R[1] + 45)),
        arrow([(990, R[1] + BH), (990, R[2])],
              ["verified + accepted"], (1140, 832), PURPLE),
        arrow([(1740, R[1] + BH), (1740, R[2])],
              ["human owner"], (1820, 832), GOLD),
    ],
    footer="End goal: compliance. Every part writes findings into "
           "the one shared store; no part closes alone. " + FOOT,
)

# ------------------------------------------------------------ quantitative
DIAGRAMS["01-quantitative"] = dict(
    title="Part 01 - Quantitative check (4x/year, deterministic)",
    height=1210,
    bands=[],
    boxes=[
        box(COL[0], 92, "Control catalogue (YAML) - Part 04",
            "thresholds, required documents, 3-month rule",
            "rules", "list", w=1900, h=92),
        box(COL[0], R[0], "Octane",
            "SE-Auftraege ~800/month, documents + closure",
            "normal", "db"),
        box(COL[1], R[0], "Ingest + validate",
            "headers DE/EN, dates, status, dedup, fail loudly",
            "normal", "funnel"),
        box(COL[2], R[0], "Python rules engine",
            "documents uploaded? age >3 months? four-eyes?",
            "normal", "check"),
        box(COL[3], R[0], "Findings store (shared)",
            "Auffaelligkeit Excel + JSON, owner + due date",
            "shared", "list"),
        box(COL[3], R[1], "TIM task + reminder (planned)",
            "SharePoint ends, Outlook interim, TIM planned",
            "planned", "bell"),
        box(COL[2], R[1], "Bearbeiter (Fachbereich)",
            "uploads document, closes order in Octane, replies",
            "normal", "envelope"),
        box(COL[1], R[1], "Re-check fresh data",
            "new export/API pull, never trust reply alone",
            "normal", "check"),
        box(COL[0], R[1], "Quant ok -> Part 02",
            "documents present: qualitative wave may open them",
            "normal", "doc"),
        box(COL[1], R[2], "Verified finding",
            "fresh data shows fix; human accept closes (Part 03)",
            "shared", "archive", w=860),
        box(COL[3], R[2], "Escalated",
            "still missing / no reply, human owner",
            "normal", "warning"),
    ],
    arrows=[
        arrow([(1240, 184), (1240, R[0])], ["rules"], (1300, 258),
              GREEN),
        arrow([(COL[0] + BW, R[0] + 45), (COL[1], R[0] + 45)],
              ["SE-Auftrag list", "CSV/Excel today", "REST planned"],
              (490, R[0] + 45)),
        arrow([(COL[1] + BW, R[0] + 45), (COL[2], R[0] + 45)],
              ["clean orders"], (990, R[0] + 45)),
        arrow([(COL[2] + BW, R[0] + 45), (COL[3], R[0] + 45)],
              ["finding: doc missing,", "age, four-eyes"],
              (1490, R[0] + 45)),
        arrow([(1740, R[0] + BH), (1740, R[1])],
              ["1 task/finding"], (1830, 520), GOLD),
        arrow([(COL[3], R[1] + 45), (COL[2] + BW, R[1] + 45)],
              ["reminder,", "human approves"],
              (1490, R[1] + 45), GOLD),
        arrow([(COL[2], R[1] + 45), (COL[1] + BW, R[1] + 45)],
              ["reply tracked"], (990, R[1] + 45), GOLD),
        arrow([(COL[1], R[1] + 45), (COL[0] + BW, R[1] + 45)],
              ["fixed?"], (490, R[1] + 45)),
        arrow([(740, R[1] + BH), (740, R[2])],
              ["yes: verified"], (860, 832), PURPLE),
        arrow([(1740, R[1] + BH), (1740, R[2])],
              ["no reply / limit"], (1830, 832), GOLD),
        # still missing loops back up to findings
        arrow([(COL[1] + 60, R[1]), (COL[1] + 60, 545),
               (COL[3] + 60, 545), (COL[3] + 60, R[0] + BH)],
              ["still missing: loop to Part 03"], (1150, 500), GOLD),
    ],
    footer="Exactly 3 calendar months = due that day, not overdue. "
           + FOOT,
)

# ------------------------------------------------------------- qualitative
# Exactly 3 sections (bands): A proof, B how it works, C API comms.
QA, QB, QC = 150, 560, 970
DIAGRAMS["02-qualitative"] = dict(
    title="Part 02 - Qualitative check (2x/year, flag only)",
    height=1360,
    bands=[
        (60, QA - 46, 1900, 330,
         "Section A - Proof / evidence: what the human gets"),
        (60, QB - 46, 1900, 330,
         "Section B - How it works: opens the file and checks"),
        (60, QC - 46, 1900, 330,
         "Section C - Communication via API (inside the bank)"),
    ],
    boxes=[
        # Section A
        box(COL[0], QA, "Template sections",
            "Ziel / Architektur / Sicherheit / Test / Freigabe",
            "rules", "list"),
        box(COL[1], QA, "Flag + evidence",
            "quote + page, confidence, what is missing",
            "normal", "doc"),
        box(COL[2], QA, "Rulebook citation",
            "rulebook version + section on every flag",
            "rules", "book"),
        box(COL[3], QA, "Human decision record",
            "accept / return + reason, name + date",
            "shared", "person"),
        # Section B
        box(COL[0], QB, "Document store",
            "real PDF/Word/Excel, inside bank, read-only",
            "normal", "archive"),
        box(COL[1], QB, "Open + extract text",
            "scanned / broken / locked = human flag, never pass",
            "normal", "doc"),
        box(COL[2], QB, "Deterministic signals",
            "empty? missing section? TBD placeholder?",
            "normal", "check"),
        box(COL[3], QB, "DekaGPT / AI triage",
            "mock today, internal model proposed, flag only",
            "planned", "doc"),
        # Section C
        box(COL[0], QC, "Document metadata API",
            "which documents, type, uploaded date (planned)",
            "planned", "db"),
        box(COL[1], QC, "File fetch inside bank",
            "content only for qual wave, no external AI",
            "planned", "funnel"),
        box(COL[2], QC, "DekaGPT adapter",
            "provider interface, unknowns to confirm",
            "planned", "envelope"),
        box(COL[3], QC, "Findings API + TIM update",
            "flag -> shared store -> task; RBAC + audit log",
            "shared", "list"),
    ],
    arrows=[
        # Section A flow
        arrow([(COL[0] + BW, QA + 45), (COL[1], QA + 45)],
              ["checked", "against"], (490, QA + 45), GREEN),
        arrow([(COL[1] + BW, QA + 45), (COL[2], QA + 45)],
              ["cites"], (990, QA + 45), GREEN),
        arrow([(COL[2] + BW, QA + 45), (COL[3], QA + 45)],
              ["decided by", "human"], (1490, QA + 45), PURPLE),
        # Section B flow
        arrow([(COL[0] + BW, QB + 45), (COL[1], QB + 45)],
              ["file"], (490, QB + 45)),
        arrow([(COL[1] + BW, QB + 45), (COL[2], QB + 45)],
              ["text"], (990, QB + 45)),
        arrow([(COL[2] + BW, QB + 45), (COL[3], QB + 45)],
              ["signals"], (1490, QB + 45)),
        # B -> A: flag becomes proof for the human
        arrow([(1740, QB), (1740, QA + BH + 60), (740, QA + BH + 60),
               (740, QA + BH)],
              ["flag + evidence quote goes up to Section A proof"],
              (1240, QA + BH + 42), GOLD),
        # Section C flow
        arrow([(COL[0] + BW, QC + 45), (COL[1], QC + 45)],
              ["metadata"], (490, QC + 45), GOLD),
        arrow([(COL[1] + BW, QC + 45), (COL[2], QC + 45)],
              ["text inside", "bank only"], (990, QC + 45), GOLD),
        arrow([(COL[2] + BW, QC + 45), (COL[3], QC + 45)],
              ["flag record"], (1490, QC + 45), PURPLE),
        # C -> B: fetched file is opened in Section B
        arrow([(240, QC), (240, QB + BH + 60), (120, QB + BH + 60),
               (120, QB + BH)],
              ["fetched file"], (300, QB + BH + 42), GOLD),
        # A -> C: decision recorded back via findings API
        arrow([(1860, QA + BH), (1860, QC)],
              ["decision", "recorded"], (1780, 700), PURPLE),
    ],
    footer="Used in the qualitative wave 2x/year (sample or full, "
           "team decides); proof feeds EZB/audit evidence. " + FOOT,
)

# ------------------------------------------------------------ finding loop
DIAGRAMS["03-finding-loop"] = dict(
    title="Part 03 - Finding loop (Auffaelligkeit lifecycle)",
    height=1210,
    bands=[],
    boxes=[
        box(COL[0], R[0], "Finding created",
            "from Part 01 or Part 02, stable ID, owner, due date",
            "shared", "list"),
        box(COL[1], R[0], "TIM task (planned)",
            "SharePoint ends, Outlook interim, 1 task per finding",
            "planned", "bell"),
        box(COL[2], R[0], "Reminder email",
            "draft by code, human approves and sends, never auto",
            "normal", "envelope"),
        box(COL[3], R[0], "Bearbeiter fixes",
            "uploads / corrects in Octane, replies by email",
            "normal", "person"),
        box(COL[3], R[1], "Reply tracked",
            "sent/reply dates, message-id, loop counter",
            "shared", "list"),
        box(COL[2], R[1], "Fresh-data re-check",
            "new Octane export/API; reply alone never closes",
            "normal", "check"),
        box(COL[1], R[1], "Human decides",
            "Kontrolleinheit accept or return with reason",
            "normal", "person"),
        box(COL[0], R[1], "Closed + evidence pack",
            "hash, rule version, emails, flags, decision",
            "normal", "archive"),
        box(COL[2], R[2], "Escalated",
            "no reply 14 days x2 / loop limit, human owner",
            "normal", "warning", w=860),
    ],
    arrows=[
        arrow([(COL[0] + BW, R[0] + 45), (COL[1], R[0] + 45)],
              ["task"], (490, R[0] + 45), GOLD),
        arrow([(COL[1] + BW, R[0] + 45), (COL[2], R[0] + 45)],
              ["reminder"], (990, R[0] + 45), GOLD),
        arrow([(COL[2] + BW, R[0] + 45), (COL[3], R[0] + 45)],
              ["email"], (1490, R[0] + 45), GOLD),
        arrow([(1740, R[0] + BH), (1740, R[1])],
              ["reply"], (1820, 520), GOLD),
        arrow([(COL[3], R[1] + 45), (COL[2] + BW, R[1] + 45)],
              ["check fix"], (1490, R[1] + 45)),
        arrow([(COL[2], R[1] + 45), (COL[1] + BW, R[1] + 45)],
              ["verified?"], (990, R[1] + 45)),
        arrow([(COL[1], R[1] + 45), (COL[0] + BW, R[1] + 45)],
              ["accept + verify"], (490, R[1] + 45), PURPLE),
        # return / still missing loops back to reminder
        arrow([(740, R[1]), (740, 515), (1240, 515),
               (1240, R[0] + BH)],
              ["return / still missing: loop"], (990, 500), GOLD),
        arrow([(1240, R[1] + BH), (1240, R[2])],
              ["limit reached"], (1380, 832), GOLD),
    ],
    footer="Two-key close: human accept AND fresh-data verify. "
           + FOOT,
)

# ----------------------------------------------------------- rules/rulebook
DIAGRAMS["04-rules-rulebook"] = dict(
    title="Part 04 - Rules and rulebook (where controls come from)",
    height=1210,
    bands=[],
    boxes=[
        box(COL[0], R[0], "DORA (EU law)",
            "Regulation (EU) 2022/2554, ICT risk, testing, "
            "third parties", "rules", "book"),
        box(COL[1], R[0], "EZB / ECB supervision",
            "Central Bank asks, bank shows control evidence",
            "rules", "book"),
        box(COL[2], R[0], "ISM + internal Vorgaben",
            "named by her, meaning not explained, not invented",
            "rules", "book"),
        box(COL[3], R[0], "SE-Prozess rulebook",
            "~88 pages, versioned, updated 2x/year, NOT in repo",
            "rules", "book"),
        box(COL[1], R[1], "Control catalogue (YAML)",
            "each control: source, evidence, quant/qual, owner",
            "rules", "list", w=860),
        box(COL[0], R[2], "Quantitative rules -> Part 01",
            "documents, 3-month age, four-eyes, freshness",
            "normal", "check"),
        box(COL[1], R[2], "Qualitative template -> Part 02",
            "Ziel/Architektur/Sicherheit/Test/Freigabe sections",
            "normal", "doc"),
        box(COL[2], R[2], "Findings cite the rule",
            "control ID + rulebook version (+ section later)",
            "shared", "list"),
        box(COL[3], R[2], "Versioning 2x/year",
            "diff catalogue, review YAML, old waves keep version",
            "normal", "archive"),
    ],
    arrows=[
        arrow([(240, R[0] + BH), (240, 550), (740, 550),
               (740, R[1])], ["obligations"], (490, 535), GREEN),
        arrow([(740, R[0] + BH), (740, R[1])],
              ["expectations"], (860, 520), GREEN),
        arrow([(1240, R[0] + BH), (1240, 550), (990, 550),
               (990, R[1])], ["vorgaben"], (1150, 535), GREEN),
        arrow([(1740, R[0] + BH), (1740, 550), (1420, 550),
               (1420, R[1] + 45)], ["extract + encode"], (1620, 535),
              GREEN),
        arrow([(620, R[1] + BH), (620, 850), (240, 850),
               (240, R[2])], ["thresholds"], (430, 835), GREEN),
        arrow([(990, R[1] + BH), (990, 880), (740, 880),
               (740, R[2])], ["template"], (1080, 865), GREEN),
        arrow([(1420, R[1] + 90), (1500, R[1] + 90), (1500, 850),
               (1240, 850), (1240, R[2])],
              ["citation"], (1450, 835), PURPLE),
        arrow([(1740, R[2]), (1740, 850), (1960, 850),
               (1960, R[1] + 65), (1420, R[1] + 65)],
              ["new version"], (1830, 835), GOLD),
    ],
    footer="She gave no concrete DORA example; article mapping is "
           "our research, labelled. " + FOOT,
)


def text_block(b):
    return (wrap(b[4], BOX_F, b[2] - 36),
            wrap(b[5], SMALL_F, b[2] - 36))


def draw_png(spec, path):
    img = Image.new("RGB", (W, spec["height"]), "white")
    d = ImageDraw.Draw(img)
    d.text((60, 24), spec["title"], fill="#16324f", font=TITLE_F)
    for x, y, w, h, label in spec["bands"]:
        d.rounded_rectangle([x, y, x + w, y + h], radius=18,
                            fill="#f7faf7", outline="#3d6b3d", width=2)
        d.text((x + 24, y + 12), label, fill="#2c4a2c", font=BAND_F)
    for route, _label, _xy, colour in spec["arrows"]:
        d.line(route, fill=colour, width=3)
        ex, ey = route[-1]
        d.ellipse([ex - 6, ey - 6, ex + 6, ey + 6], fill=colour)
    for b in spec["boxes"]:
        x, y, bw, bh, _, _, style, _ = b
        fill, outline = STYLES[style]
        d.rounded_rectangle([x, y, x + bw, y + bh], radius=14,
                            fill=fill, outline=outline, width=3)
        if style == "planned":
            for sx in range(x + 14, x + bw - 14, 24):
                d.line([sx, y, sx + 12, y], fill="white", width=5)
                d.line([sx, y + bh, sx + 12, y + bh],
                       fill="white", width=5)
            for sy in range(y + 14, y + bh - 14, 24):
                d.line([x, sy, x, sy + 12], fill="white", width=5)
                d.line([x + bw, sy, x + bw, sy + 12],
                       fill="white", width=5)
        title_lines, purpose_lines = text_block(b)
        block_h = len(title_lines) * 27 + 8 + len(purpose_lines) * 21
        ty = y + (bh - block_h) / 2
        for ln in title_lines:
            d.text((x + bw / 2, ty), ln, fill="#16324f",
                   font=BOX_F, anchor="ma")
            ty += 27
        ty += 8
        for ln in purpose_lines:
            d.text((x + bw / 2, ty), ln, fill="#44566a",
                   font=SMALL_F, anchor="ma")
            ty += 21
    for b in spec["boxes"]:
        draw_icon_png(d, b[7], b[0] + 6, b[1] + 6, STYLES[b[6]][1])
    for _route, label, (lx, ly), colour in spec["arrows"]:
        ty = ly - (len(label) - 1) * 10
        for ln in label:
            for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
                d.text((lx + dx, ty + dy), ln, fill="white",
                       font=LABEL_F, anchor="mm")
            d.text((lx, ty), ln,
                   fill="#5a4310" if colour == GOLD else "#2c4a66",
                   font=LABEL_F, anchor="mm")
            ty += 20
    for i, ln in enumerate(wrap(spec["footer"], SMALL_F, W - 120)):
        d.text((60, spec["height"] - 78 + i * 22), ln,
               fill="#44566a", font=SMALL_F)
    img.save(path)


def draw_svg(spec, path):
    h = spec["height"]
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" '
             f'height="{h}" viewBox="0 0 {W} {h}">',
             '<rect width="100%" height="100%" fill="white"/>',
             '<text x="60" y="58" font-family="sans-serif" '
             'font-size="34" font-weight="bold" fill="#16324f">'
             f'{spec["title"]}</text>']
    for x, y, w, bh, label in spec["bands"]:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" '
                     f'height="{bh}" rx="18" fill="#f7faf7" '
                     'stroke="#3d6b3d" stroke-width="2"/>')
        parts.append(f'<text x="{x + 24}" y="{y + 34}" '
                     'font-family="sans-serif" font-size="20" '
                     f'font-weight="bold" fill="#2c4a2c">{label}</text>')
    label_parts = []
    for route, label, (lx, ly), colour in spec["arrows"]:
        points = " ".join(f"{x},{y}" for x, y in route)
        parts.append(f'<polyline points="{points}" fill="none" '
                     f'stroke="{colour}" stroke-width="3"/>')
        ex, ey = route[-1]
        parts.append(f'<circle cx="{ex}" cy="{ey}" r="6" '
                     f'fill="{colour}"/>')
        ty = ly - (len(label) - 1) * 10 + 5
        for ln in label:
            label_parts.append(
                f'<text x="{lx}" y="{ty}" font-family="sans-serif" '
                'font-size="15" font-weight="bold" '
                f'fill="{"#5a4310" if colour == GOLD else "#2c4a66"}" '
                'stroke="white" stroke-width="4" paint-order="stroke" '
                f'text-anchor="middle">{ln}</text>')
            ty += 20
    for b in spec["boxes"]:
        x, y, bw, bh, _, _, style, _ = b
        fill, outline = STYLES[style]
        dash = ' stroke-dasharray="12 9"' if style == "planned" else ""
        parts.append(f'<rect x="{x}" y="{y}" width="{bw}" '
                     f'height="{bh}" rx="14" fill="{fill}" '
                     f'stroke="{outline}" stroke-width="3"{dash}/>')
        title_lines, purpose_lines = text_block(b)
        block_h = len(title_lines) * 27 + 8 + len(purpose_lines) * 21
        ty = y + (bh - block_h) / 2 + 21
        for ln in title_lines:
            parts.append(f'<text x="{x + bw // 2}" y="{ty:.0f}" '
                         'font-family="sans-serif" font-size="21" '
                         'font-weight="bold" fill="#16324f" '
                         f'text-anchor="middle">{ln}</text>')
            ty += 27
        ty += 8 - 21 + 16
        for ln in purpose_lines:
            parts.append(f'<text x="{x + bw // 2}" y="{ty:.0f}" '
                         'font-family="sans-serif" font-size="16" '
                         f'fill="#44566a" text-anchor="middle">'
                         f'{ln}</text>')
            ty += 21
    parts.extend(label_parts)
    for b in spec["boxes"]:
        parts.append(svg_icon(b[7], b[0] + 6, b[1] + 6,
                              STYLES[b[6]][1]))
    for i, ln in enumerate(wrap(spec["footer"], SMALL_F, W - 120)):
        parts.append(f'<text x="60" y="{h - 56 + i * 22}" '
                     'font-family="sans-serif" font-size="16" '
                     f'fill="#44566a">{ln}</text>')
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, spec in DIAGRAMS.items():
        draw_png(spec, OUT / f"{name}.png")
        draw_svg(spec, OUT / f"{name}.svg")
        print(f"Wrote docs/parts/{name}.png and .svg")
