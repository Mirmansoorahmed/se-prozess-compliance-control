"""One-command local demo for SE-Prozess Compliance Control.

Synthetic data only. No API keys, no network. Runs:
  1. generate synthetic SE-Auftrag export (~800/month population)
  2. quantitative check            -> findings Excel + JSON
  3. qualitative file triage       -> real PDF/DOCX/TXT/XLSX opened, flag-only
  4. workflow simulation (100)     -> reminder/reply/re-check/human loop
  5. HTML report                   -> demo/output/demo-report.html

Usage (from repo root):
    python demo/run_demo.py [--no-open]

Exit code 0 means the demo itself ran; findings are expected
(the CLI exits 1 when Auffaelligkeiten exist — that is the point).
"""

from __future__ import annotations

import argparse
import html
import json
import subprocess
import sys
import webbrowser
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEMO = ROOT / "demo"
OUT = DEMO / "output"
AS_OF = "2026-12-11"


def run(label: str, args: list[str], ok_codes=(0,)) -> subprocess.CompletedProcess:
    print(f"\n=== {label} ===")
    print(" ".join(args))
    proc = subprocess.run(
        [sys.executable, *args], cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    tail = "\n".join(proc.stdout.strip().splitlines()[-6:])
    if tail:
        print(tail)
    if proc.returncode not in ok_codes:
        print(f"FEHLER: Schritt '{label}' endete mit Code {proc.returncode}")
        raise SystemExit(proc.returncode)
    return proc


def esc(value) -> str:
    return html.escape(str(value))


def table(headers, rows):
    head = "".join(f"<th>{esc(h)}</th>" for h in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>"
        for row in rows
    )
    return f"<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def build_report(quant: dict, qual: dict, workflow: dict) -> Path:
    findings = quant["findings"]
    qual_findings = [f for f in qual["findings"]
                     if f.get("type") != "quantitative"]
    by_app = Counter(f["application"] for f in findings)
    by_bucket = Counter(f.get("aging_bucket", "-") for f in findings)
    sample = findings[:12]
    waves = workflow["waves"]
    final = waves[-1]["counts"]

    cards = [
        ("SE-Auftraege geprueft", quant["order_count"]),
        ("Quantitative Auffaelligkeiten", quant["open_count"]),
        ("Qualitative Flags (Dateien)", len(qual_findings)),
        ("Loop-Simulation: abgeschlossen",
         final.get("ABGESCHLOSSEN", 0)),
        ("Loop-Simulation: eskaliert", final.get("ESKALIERT", 0)),
    ]
    card_html = "".join(
        f'<div class="card"><div class="num">{esc(v)}</div>'
        f'<div class="lbl">{esc(k)}</div></div>' for k, v in cards)

    sample_rows = [[
        f["se_auftrag"], f["application"], f["bearbeiter"],
        f.get("expected", ""), f.get("actual", ""), f["severity"],
    ] for f in sample]
    qual_rows = [[
        f["se_auftrag"], f.get("expected", ""), f.get("actual", ""),
        f.get("note", "human review required"),
    ] for f in qual_findings] or [["-", "keine Flags", "", ""]]
    wave_rows = [[w["wave"], w["at"],
                  ", ".join(f"{k}={v}" for k, v in w["counts"].items() if v),
                  w["note"]] for w in waves]
    app_rows = [[k, v] for k, v in by_app.most_common()]
    bucket_rows = [[k, by_bucket[k]] for k in sorted(by_bucket)]

    page = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<title>SE-Prozess Compliance Control — Demo-Bericht</title>
<style>
body{{font-family:Segoe UI,Arial,sans-serif;margin:2rem auto;max-width:1000px;
padding:0 1rem;color:#1a2b3c;line-height:1.5}}
h1{{color:#14304d}} h2{{color:#14304d;border-bottom:2px solid #cfe0ee;
padding-bottom:.3rem;margin-top:2rem}}
.cards{{display:flex;flex-wrap:wrap;gap:1rem}}
.card{{background:#eef4fa;border:1px solid #b9d2e8;border-radius:10px;
padding:1rem;min-width:160px;text-align:center}}
.num{{font-size:2rem;font-weight:700}} .lbl{{font-size:.85rem;color:#445}}
table{{border-collapse:collapse;width:100%;margin:.6rem 0;font-size:.9rem}}
th,td{{border:1px solid #c9d8e6;padding:.4rem .6rem;text-align:left;
vertical-align:top}} th{{background:#14304d;color:#fff}}
tr:nth-child(even) td{{background:#f4f8fc}}
.rules{{background:#eaf5ec;border:1px solid #a9cfae;border-radius:10px;
padding:1rem}} .warn{{background:#fff6e0;border:1px solid #e3c878;
border-radius:10px;padding:1rem}}
@media print{{body{{margin:0}} .card{{break-inside:avoid}}}}
</style></head><body>
<h1>SE-Prozess Compliance Control — Demo</h1>
<p><strong>Synthetische Demo-Daten.</strong> Fiktive Firma
„RheinMain Wertpapierhaus GmbH“, keine echten Bankdaten, kein
echtes Regelbuch. Stichtag: {AS_OF}.</p>

<div class="rules"><strong>Regeln:</strong> DORA + EZB/ECB + ISM +
interne Vorgaben &rarr; SE-Prozess-Regelbuch (ca. 88 Seiten, nicht
in unserem Besitz) &rarr; Control-Katalog (YAML) &rarr;
quantitative Regeln + qualitative Vorlage.
Quantitativ 4&times;/Jahr, qualitativ 2&times;/Jahr,
Entscheidung immer beim Menschen.</div>

<h2>Ergebnis auf einen Blick</h2>
<div class="cards">{card_html}</div>

<h2>1. Quantitative Pruefung (4&times;/Jahr)</h2>
<p>Regeln: Auftrag laenger als 3 Kalendermonate offen,
Pflichtdokumente (Architektur, Sicherheit, Testkonzept, Freigabe)
fehlen und sind faellig, Selbstfreigabe (Vier-Augen),
veraltete Nachweise, fehlender ICT-Register-Eintrag.
Genau 3 Monate alt = an dem Tag faellig, nicht ueberfaellig.</p>
<h3>Beispiel-Auffaelligkeiten (erste {len(sample)} von {len(findings)})</h3>
{table(["SE-Auftrag","Anwendung","Bearbeiter","Erwartet","Ist","Schwere"],
       sample_rows)}
<h3>Nach Anwendung</h3>{table(["Anwendung","Findings"], app_rows)}
<h3>Nach Alter (Monate)</h3>{table(["Alter","Findings"], bucket_rows)}

<h2>2. Qualitative Pruefung (2&times;/Jahr, nur Flag)</h2>
<p>Echte Dateien (PDF/DOCX/TXT/XLSX) werden geoeffnet und gegen
die Vorlage geprueft: Ziel, Architektur, Sicherheit, Test,
Freigabe. Leere Dateien, Platzhalter (TBD/TODO) und gescannte
PDFs ohne Text werden markiert. <strong>Das Tool gibt nie
automatisch frei</strong> — ein Mensch entscheidet.</p>
{table(["SE-Auftrag","Erwartet","Ist","Hinweis"], qual_rows)}

<h2>3. Finding-Loop (100 Auftraege, Simulation)</h2>
<p>Auffaelligkeit &rarr; Erinnerung (Mensch gibt Versand frei)
&rarr; Antwort &rarr; erneute Pruefung mit frischen Daten
&rarr; qualitative Pruefung &rarr; Mensch entscheidet &rarr;
geschlossen nur nach Freigabe <em>und</em> Verifizierung.
Erinnerung alle 14 Tage, taeglicher Lauf morgens und
Re-Check mittags (12/13 Uhr).</p>
{table(["Welle","Datum","Staende","Notiz"], wave_rows)}

<h2>Ehrlich: was das hier ist — und was nicht</h2>
<div class="warn"><ul>
<li>Synthetische Daten, fiktive Firma, kein Produktionsbetrieb.</li>
<li>Das 88-Seiten-Regelbuch ist <strong>nicht</strong> in
unserem Besitz; Regeln sind Annahme + DORA/EZB-Recherche,
mit dem Team zu bestaetigen.</li>
<li>Keine echte AI im Code: AI-Triage ist ein Mock.
DekaGPT/Jev sind nicht angeschlossen.</li>
<li>Octane-API und TIM-Workflow sind geplant, nicht gebaut;
heute Export-Liste + Excel/JSON.</li>
</ul></div>
<p>Diagramme: <a href="../../docs/design-architecture.svg">
Architektur</a> · <a href="../../docs/parts/01-quantitative.svg">
Part 01 Quantitativ</a> · <a href="../../docs/parts/02-qualitative.svg">
Part 02 Qualitativ</a> · <a href="../../docs/deployment.svg">
Deployment</a></p>
</body></html>"""
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / "demo-report.html"
    target.write_text(page, encoding="utf-8")
    return target


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--no-open", action="store_true",
                    help="Bericht nicht im Browser oeffnen")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    cli = ["-m", "se_control.cli"]

    run("1/5 Synthetische SE-Auftraege erzeugen",
        ["demo/generate_se_demo.py"])
    run("2/5 Quantitative Pruefung (429 Findings erwartet)",
        [*cli, "se-auftraege", "demo/se-auftraege-export.csv",
         "se-rules.yaml", "--as-of", AS_OF,
         "--excel", "demo/output/auffaelligkeiten.xlsx",
         "--json", "demo/output/auffaelligkeiten.json"],
        ok_codes=(0, 1))
    run("3/5 Qualitative Demo-Dateien erzeugen",
        ["demo/generate_demo_documents.py"])
    run("4/5 Qualitative Pruefung: echte Dateien oeffnen, nur Flag",
        [*cli, "se-auftraege", "demo/se-auftraege-export.csv",
         "se-rules.yaml", "--as-of", AS_OF,
         "--qualitative-dir", "demo/documents",
         "--json", "demo/output/auffaelligkeiten-qualitativ.json"],
        ok_codes=(0, 1))
    run("5/5 Finding-Loop Simulation (100 Auftraege)",
        [*cli, "workflow-demo", "--rules", "se-rules.yaml",
         "--json", "demo/output/workflow-simulation.json"])

    quant = json.loads((OUT / "auffaelligkeiten.json")
                       .read_text(encoding="utf-8"))
    qual = json.loads((OUT / "auffaelligkeiten-qualitativ.json")
                      .read_text(encoding="utf-8"))
    workflow = json.loads((OUT / "workflow-simulation.json")
                          .read_text(encoding="utf-8"))
    report = build_report(quant, qual, workflow)
    qual_flags = qual["open_count"] - quant["open_count"]

    print("\n================ DEMO FERTIG ================")
    print(f"SE-Auftraege geprueft:        {quant['order_count']}")
    print(f"Quantitative Auffaelligkeiten: {quant['open_count']}")
    print(f"Qualitative Flags:             {qual_flags}")
    final = workflow["waves"][-1]["counts"]
    print(f"Loop 100: abgeschlossen={final.get('ABGESCHLOSSEN', 0)} "
          f"eskaliert={final.get('ESKALIERT', 0)}")
    print(f"Bericht (Browser):  {report}")
    print(f"Findings Excel:     {OUT / 'auffaelligkeiten.xlsx'}")
    print(f"Findings JSON:      {OUT / 'auffaelligkeiten.json'}")
    print("Synthetische Daten. Mensch entscheidet, nie Blind-Close.")
    if not args.no_open:
        webbrowser.open(report.as_uri())
    return 0


if __name__ == "__main__":
    sys.exit(main())
