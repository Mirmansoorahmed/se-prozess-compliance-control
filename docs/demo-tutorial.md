# Demo-Tutorial — Desktop par chalao, interview mein dikhao

Owner direction 12 Dec 2026: demo aisi ready ho ke Mir apne
Windows desktop par chala kar dikha sake, Monday/Tuesday
interview ho to bhi chale, 10/15/20/30 minute ke options hon,
local hi chalaye.

**Ek line mein:** ZIP download karo, `demo\run-demo.bat` par
double-click karo, browser mein report khul jayegi.
Synthetische Daten, keine API-Keys, Installation ke baad
kein Netzwerk.

---

## 1. Windows desktop setup (pehli dafa, ~5 minute)

1. **Python check:** Eingabeaufforderung (cmd) kholo, likho
   `py --version`. `Python 3.10` ya zyada aaye to theek hai.
   Na aaye to python.org se Python installieren, Installation
   mein **„Add python.exe to PATH“** ankreuzen.
2. **Project lo:** GitHub par
   `Mirmansoorahmed/se-prozess-compliance-control` kholo,
   grüner **Code**-Button → **Download ZIP**. ZIP entpacken,
   masalan `Desktop\se-prozess-compliance-control`.
   (Git hai to `git clone` bhi chalega, zaroori nahi.)
3. **Chalao:** Folder mein `demo` kholo,
   **`run-demo.bat` par double-click** karo.
   Pehli dafa `.venv` banta hai aur Pakete installieren hote
   hain (Internet chahiye, ek dafa). Us ke baad offline chalta hai.
4. **Screen par kya dikhega:** Schwarzes Fenster, 5 Schritte,
   aakhir mein:
   `SE-Auftraege geprueft: 2356`,
   `Quantitative Auffaelligkeiten: 429`,
   `Qualitative Flags: 5`,
   `Loop 100: abgeschlossen=88 eskaliert=12`.
   Phir Browser mein `demo\output\demo-report.html` khulta hai.
   Findings-Excel liegt daneben:
   `demo\output\auffaelligkeiten.xlsx`.
5. **PowerShell pasand hai to:**
   `powershell -ExecutionPolicy Bypass -File demo\run-demo.ps1`
   Linux/macOS: `bash demo/run-demo.sh`.

### Troubleshooting

| Problem | Hal |
|---|---|
| „Python nicht gefunden“ | Python installieren, PATH-Haken, Fenster neu kholo |
| PowerShell Script blockiert | `run-demo.bat` use karo, ya oben wala Bypass-Befehl |
| Installation fail (kein Internet) | Ek dafa Internet se chalao, phir offline |
| Browser nahi khula | `demo\output\demo-report.html` double-click karo |
| Zahlen anders | Stichtag fixed hai (2026-12-11), Zahlen wahi aani chahiye: 2356 / 429 / 5 / 88+12 |
| Fenster band ho gaya | `.bat` mein `pause` hai; Fehler-Text screenshot lo |

Interview se pehle ek dafa ghar par poora chala kar dekho.
Report pehle se khuli rakho, taake live kuch atke to bhi
dikha sako. Excel-Datei bhi khuli rakho (Findings-Blatt).

---

## 2. Demo scripts — 10 / 15 / 20 / 30 minute

German Sätze simple B2, bolne ke liye. Roman-Urdu-Notizen
sirf tumhare liye, bolna German mein hai.
Har script mein wahi sach: synthetisch, Regelbuch nahi hai,
AI Mock hai, Mensch entscheidet.

### 10 Minuten — Kurz-Demo

1. **Opening (1 min):** „Guten Tag. Ich zeige Ihnen mein
   Projekt: SE-Prozess Compliance Control. Die Fachbereiche
   bauen und pflegen Anwendungen. Jeder Änderung braucht einen
   SE-Auftrag mit Dokumenten. Bei ungefähr 800 Aufträgen im
   Monat kann das niemand von Hand prüfen.“
   *(Notiz: Problem pehle, Tool baad mein.)*
2. **Quantitativ (3 min):** Report dikhao, Zahlen:
   „Hier sind 2.356 synthetische Aufträge. Das Tool prüft:
   Ist der Auftrag länger als drei Monate offen? Fehlen
   Dokumente? Hat die gleiche Person freigegeben? Ergebnis:
   429 Auffälligkeiten, mit Bearbeiter und Frist.“
   Ek Finding Excel mein dikhao.
3. **Qualitativ (3 min):** „Viermal im Jahr quantitativ,
   zweimal qualitativ. Das Tool öffnet echte Dateien, PDF
   und Word, und markiert: leer, Abschnitt fehlt, Platzhalter.
   Es gibt nie automatisch frei. Ein Mensch entscheidet.“
4. **Loop (2 min):** „100 Aufträge in der Simulation:
   Erinnerung, Antwort, erneute Prüfung mit frischen Daten.
   88 abgeschlossen, 12 eskaliert. Geschlossen wird nur nach
   Freigabe und Verifizierung, nie blind.“
5. **Schluss (1 min):** „Die Daten sind synthetisch. Das
   Regelbuch habe ich nicht. Octane-API und TIM sind geplant.
   Ich freue mich auf Ihre Fragen.“

### 15 Minuten — Standard-Demo

10-Minuten-Script plus:

- **Regeln (2 min):** „Die Regeln kommen von DORA, EZB, ISM
  und internen Vorgaben. Daraus entsteht das SE-Prozess-
  Regelbuch, ungefähr 88 Seiten. Daraus mache ich einen
  Control-Katalog in YAML. Eine neue Regel ist eine Änderung
  in YAML, nicht im Code.“
- **Ein Beispiel tief (2 min):** Ek Finding lo: Auftrag,
  3-Monate-Regel, fehlendes Sicherheitsdokument, Erinnerung,
  Antwort, frische Daten, verifiziert.
- **Daily Rhythm (1 min):** „Morgens um sieben läuft die
  Prüfung, mittags um zwölf oder eins der Re-Check. So sieht
  das Team jeden Tag, was fehlt.“

### 20 Minuten — Mit Architektur

15-Minuten-Script plus:

- **Teile (3 min):** Diagramme dikhao
  (`docs/parts/00-overview.svg` bis `04`): Regeln, quantitativ,
  qualitativ mit drei Abschnitten (Beweis, Öffnen und Prüfen,
  API-Kommunikation), Finding-Loop. „Getrennt, aber verbunden
  über einen gemeinsamen Findings-Speicher.“
- **Deployment (2 min):** „Deployment nur in der Bank:
  Test, UAT mit der Kontrolleinheit, Freigabe durch Senior
  oder Process Owner, dann Produktion als geplanter Job.
  Kein Public Cloud, keine Bankdaten nach außen.“

### 30 Minuten — Tief, mit Fragen

20-Minuten-Script plus:

- **PDF-Check live (3 min):** Ek Demo-Dokument kholo,
  leere/gestempelte Datei dikhao: „Das Tool zählt Seiten,
  liest Text, sucht Ziel, Architektur, Sicherheit, Test,
  Freigabe. Gescannte PDF ohne Text wird markiert, nie
  freigegeben.“
- **Sicherheit/Ehrlichkeit (3 min):** „Keine echte AI im
  Code, nur ein Mock hinter einer Schnittstelle. DekaGPT
  wäre der interne Weg, mit Freigabe. Deterministisch heißt:
  gleiche Daten, gleiche Regeln, gleiches Ergebnis.“
- **Phasen (2 min):** „Phase eins quantitativ, zwei
  qualitativ, drei TIM-Workflow, dann Pilot und UAT,
  Octane-API später. Zuerst würde ich mit dem Team die
  echten Regeln und Spalten bestätigen.“
- **Fragen (2 min):** „Welche Spalten hat Ihr Export?
  Welche Dokumente sind Pflicht? Wie sieht Ihr TIM-Import aus?“

---

## 3. Was NICHT behaupten (ehrlich bleiben)

- **Nicht:** echte Bankdaten / echter Export / Produktion.
  **Sagen:** synthetische Demo, fiktive Firma.
- **Nicht:** „Ich habe das 88-Seiten-Regelbuch.“
  **Sagen:** Regelbuch nicht in meinem Besitz, Regeln sind
  Annahme + DORA/EZB-Recherche, Team bestätigt.
- **Nicht:** „Die AI entscheidet / DekaGPT ist angeschlossen.“
  **Sagen:** AI-Triage ist ein Mock, Flag nur, Mensch entscheidet.
- **Nicht:** „Octane/TIM ist verbunden.“
  **Sagen:** heute Export-Liste, API und TIM geplant.
- **Nicht:** DORA-Beispiel von Frau Qalouh erfunden.
  Sie nannte DORA/EZB/ISM als Quellen, kein konkretes Beispiel;
  Artikel-Mapping ist eigene Recherche.
- Zahlen ohne Test-/Scan-Ergebnisse im CV; Demo-Zahlen
  (2356/429/5/88+12) im Gespräch sind okay, weil live gezeigt.
