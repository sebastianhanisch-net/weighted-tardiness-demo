# ATC – wenn keine einfache Regel mehr beweisbar optimal ist – Streamlit-Demo

**[→ Demo live ausprobieren](https://sebastianhanisch-weighted-tardiness-demo.streamlit.app/)**

Fünftes Stück der **Klassische-Scheduling-Theorie-Linie** der "Konzepte"-Reihe für die Website "Sebastian Hanisch
– Operations Research und Machine Learning": $n$ Aufträge mit Bearbeitungszeit $p_j$, Fälligkeit $d_j$ und Gewicht
$w_j$ auf **einer** Maschine, Ziel ist die GEWICHTETE Summe der Verspätungen zu minimieren
($1||\sum w_j T_j$, mit $T_j = \max(0, C_j - d_j)$).

**Einordnung in die Linie:** Das erste **stark NP-schwere** Stück (Lawler 1977; Lenstra, Rinnooy Kan & Brucker
1977) - anders als SPT, EDD, Moore-Hodgson und WSPT (Stücke 1-4) gibt es hier KEINE einfache Regel mehr, die
beweisbar optimal ist, sobald Frist UND Gewicht gleichzeitig zählen (sofern P≠NP). Eine der bekanntesten und stärksten einfachen Vorrangregeln dafür ist **ATC**
(Apparent Tardiness Cost, Vepsalainen & Morton 1987). `warehouse-transfer-demo` setzt eine angepasste Variante von
ATCS (ATC mit Rüstzeiten) ein: Leerfahrt statt Rüstzeit, Nenner mittlere Teilfahrtdauer. Hier steht ATC selbst im Mittelpunkt, mit CP-SAT
(OR-Tools) als exakter Gegenprobe für kleine Instanzen.
```
SPT (1||ΣCⱼ, Vertauschungsargument)                                              [Stück 1]
EDD (1||Lmax, dasselbe Beweismuster, andere Zielfunktion)                        [Stück 2]
Moore-Hodgson (1||ΣUⱼ, EDD + gezieltes Streichen)                                [Stück 3]
WSPT / Smith's Rule (1||ΣwⱼCⱼ, verallgemeinert SPT mit Gewichten)                [Stück 4]
 └─ ATC (1||ΣwⱼTⱼ, stark NP-schwer - erstes Stück ohne Beweis)                   [dieses Stück]
Johnson-Regel (F2||Cmax, zweite Maschine)                                        [Folgestück]
LPT (Pm||Cmax, parallele Maschinen)                                              [Folgestück]
Job Shop (Konvergenzpunkt: Reihenfolge UND Maschinenwahl)                        [Folgestück]
```

Ergebnis in Kürze: bei 20 Aufträgen mit Fristen UND Gewichten liegt Σ wⱼTⱼ im Mittel über 5 feste Instanzen **111,6 %** (EDD, ignoriert
Gewichte), **189,6 %** (WSPT, ignoriert Fristen) und **597,0 %** (zufällige Reihenfolge) über dem von ATC.
**Der ehrliche Bruch ist hier ein anderer als in Stück 1-4**: ATC trifft das exakte Optimum NICHT zuverlässig -
selbst OHNE Rüstzeiten (exakt nachgerechnet über 2000 Instanzen je Größe fällt die Trefferquote von rund 96 % bei n=2 auf rund 37 %
bei n=9). Auf dem Werkstatt/Logistik-Vehikel liegt ATC mit Rüstzeiten deutlich weiter vom Optimum (bei 8 Aufträgen und 500
Instanzen rund **10 %** ohne Rüstzeit und **26 bis 29 %** bei 15 bis 60 Minuten je Familienwechsel) - und ATC kann im
Einzelfall auch schlechter abschneiden als die einfacheren, "falschen" Regeln EDD oder WSPT.

| Frage | Ergebnis (Mittel über 5 feste Instanzen, Seeds 100000–100004, mit je 3 Ketten-Seeds) |
|---|---|
| Standardfall (20 Aufträge) | ✅ Σ wⱼTⱼ liegt bei EDD **111,6 %**, bei WSPT **189,6 %**, bei Zufall **597,0 %** über dem von ATC |
| **Trefferquote gegen das Optimum (n=2..9)** | ❌ über 2000 Instanzen je Größe von rund 96 % auf rund 37 % (5 Instanzen wie im App-Experiment: sprunghaft, bei n=9 20 %) - ATC ist eine Heuristik, KEIN Beweis |
| **Rechenzeit** | ➖ CP-SAT bei n=9 bereits mehrere Sekunden (Zeitlimit 15 s), ATC unter einer Millisekunde |
| **Vehikel Werkstatt/Logistik** | ❌ Rüstzeit 0/5/15/30/60 Minuten, 8 Aufträge: **1,9/12,1/12,1/20,4/24,0 %** über dem Optimum (5 Instanzen); auf 500 Instanzen 9,6/18,4/26,8/29,4/25,9 % |

## Was die Demo zeigt

1. **ATC in Aktion** (Schritt-Slider): **Aufträge** (Bearbeitungszeit, Farbe nach Gewicht) → **Einplanen**
   (Regler "eingeplante Aufträge", pünktlich/verspätet farblich markiert) → **Ergebnis** (Σ wⱼTⱼ-Kurve ATC gegen
   EDD).
2. **Was ATC bringt - und wo es aufhört:** ATC, EDD (falsche Regel hier), WSPT (falsche Regel hier), zufällige
   Reihenfolge, CP-SAT-Gegenprobe (n ≤ 9, mit Beweis-Status); auf dem Werkstatt/Logistik-Vehikel zusätzlich der
   Rüstzeit-Term (vereinfacht, in Anlehnung an ATCS: geteilt durch die mittlere Bearbeitungszeit statt durch die
   mittlere Rüstzeit).
3. **📐 Sweep** über die Anzahl der Aufträge.
4. **🔬 Experimente auf Abruf:** CP-SAT gegen ATC über n = 2 bis 9 (ehrliche Trefferquote, kein Beweis-Check);
   Rechenzeit CP-SAT (Zeitlimit) gegen ATC (O(n²)); Rüstzeit-Härtetest auf dem Werkstatt/Logistik-Vehikel.
5. **🚧 Grenzen:** Tabelle "Annahme – was passiert – wer setzt an" - die erste Zeile ist hier "es gibt eine
   einfache, beweisbar optimale Regel" selbst.

Regler: Aufträge (2–60), **Vehikel** (Neutral/Werkstatt-Logistik – bei Werkstatt zusätzlich Rüstzeit und Anzahl
Familien), Seed der Instanz (+ 🎲), Seed der Kette (+ 🎲, steuert nur die zufällige Vergleichsreihenfolge - ATC
selbst ist deterministisch).

## Die zwei Vehikel (gelten für die ganze Linie)

- **Neutral** (`wt_scenario.py`): $n$ Aufträge mit Bearbeitungszeit $p_j \sim U(1, 100)$, Fälligkeit $d_j$ nach
  dem TF/RDD-Schema (wie Stück 1-4) und Gewicht $w_j \in \{1,2,4\}$ (wie Stück 4) - hier zum ersten Mal BEIDES
  gleichzeitig load-bearing, genau das macht das Problem stark NP-schwer.
- **Werkstatt/Logistik** (`wt_scenario_logistik.py`): dieselben Aufträge, aber in Familien mit fester Rüstzeit
  beim Wechsel (wie in Stück 1/3/4). Rüstzeit 0 kollabiert strukturell exakt zum neutralen Vehikel (ATC liefert
  bitidentische Reihenfolgen, per Test belegt) - anders als in Stück 1-4 ist das aber KEIN Beweis, dass der
  Rüstzeit-0-Abstand zum Optimum automatisch null ist, weil ATC selbst schon ohne Rüstzeiten nicht bewiesen
  optimal ist (siehe "Was nicht funktioniert hat" unten).

## Modell und Verfahren

- **Instanz** (`wt_scenario.py`, `wt_scenario_logistik.py`): Bearbeitungszeiten, Fristen, Gewichte, Familien und
  Rüstzeit-Matrix, Seed-erzeugt wie jede andere Konzepte-Linie dieser Website.
- **ATC** (`wt_algorithm.py`): dynamische Dispatching-Regel (Vepsalainen & Morton 1987) - zu jedem
  Entscheidungszeitpunkt den Auftrag mit dem höchsten Prioritätsindex wählen, $K$ gegen die eigene
  Instanzverteilung gerastert (0,9 für den Fristen-Term, 0,5 für den Rüstzeit-Term - gerastert wie
  ATCS_K1/K2 in `warehouse-transfer-demo`). Der Rüstzeit-Term ist vereinfacht, in Anlehnung an ATCS: er teilt durch
  die mittlere Bearbeitungszeit, ATCS durch die mittlere Rüstzeit. Der erste
  dynamische (nicht statisch sortierende) Algorithmus dieser
  Linie.
- **CP-SAT** (`wt_algorithm.solve_exact`): ein Kreis-Modell (Depot-Knoten + ein Knoten je Auftrag, `AddCircuit`,
  wie `fahrzeugflotte-demo`s `fz_exact.py`) - EIN Modell für beide Vehikel, kollabiert bei Rüstzeit 0 automatisch
  zum rüstzeitfreien Fall.
- **Auswertung** (`wt_evaluation.py`): Kennzahlen, Sweep, Optimalitäts- und Timing-Messreihe, Rüstzeit-Härtetest.

## Was nicht funktioniert hat / Grenzen

- **Vorab-Vermutung: "ATC trifft das Optimum zuverlässig genug für eine 100-%-Trefferquote wie in Stück 1-4"**
  - **widerlegt, und zwar deutlich**: die Trefferquote sinkt mit wachsendem n (über 2000 Instanzen je Größe von
    rund 96 % bei n=2 auf rund 37 % bei n=9; mit 5 Instanzen je Größe, wie in der App, sprunghaft) - anders als bei
    den bewiesenen Regeln der Stücke 1-4 ist das hier der NORMALFALL, kein Fehler. Ein K-Parameter-Raster (0,5 bis
    4,5) über das eigene Instanzschema hat die mittlere Abweichung auf den Rasterinstanzen von rund 15 % auf rund
    4 % gedrückt (auf neuen Instanzen rund 9 %), aber nicht auf null.
- **Der Rüstzeit-0-Fall ist KEIN Nulltest mehr**: in Stück 1-4 kollabierte die Vehikel-B-Härtekurve bei Rüstzeit
  0 automatisch auf 0 %, weil die Regel selbst bewiesen optimal war. Hier liegt der Rüstzeit-0-Abstand bereits
  über null (auf 500 Instanzen mit 8 Aufträgen im Mittel rund 10 %; derselbe heuristische Grundfehler wie ohne Vehikel B) - die KORREKTE Konsistenzprüfung ist
  stattdessen strukturell: ATCs Reihenfolge bei Rüstzeit 0 ist bitidentisch mit der auf dem neutralen Vehikel
  (per Test belegt), nicht "trifft das Optimum".
- **Dieses CP-SAT-Modell ist in der Demo nur bis $n = 9$ im Einsatz:** darüber bleibt der Beweis innerhalb des
  Zeitlimits oft aus. Das ist eine Grenze dieses Modells, nicht des Problems; spezialisierte exakte Verfahren kommen
  viel weiter.
- **Synthetische Instanzen:** Bearbeitungszeiten gleichverteilt, Fristen nach dem TF/RDD-Schema, Gewichte aus
  einer festen Verteilung, keine Präzedenzen, ein Auftrag = eine Operation.

## Verifikation

- **CP-SAT gegen unabhängige Brute-Force-Vollaufzählung** (mit und ohne Rüstzeiten): ohne Rüstzeiten für
  n = 3 bis 7 über mehrere Seeds, mit Rüstzeiten eine Instanz mit n = 6 stimmt das Kreis-Modell mit einer
  unabhängigen `itertools.permutations`-Vollaufzählung überein - der exakte Löser selbst ist geprüft, nicht nur behauptet.
- **Struktureller Konsistenz-Test**: ATCs Reihenfolge auf dem Werkstatt/Logistik-Vehikel mit Rüstzeit 0 ist
  bitidentisch mit der auf dem neutralen Vehikel.
- **Handrechnung:** eine kleine, von Hand nachgerechnete Instanz (2 Aufträge, ein wichtiger mit knapper Frist
  gegen einen unwichtigen mit lockerer Frist) bestätigt, dass ATC den wichtigen zuerst einplant.
- **Die Ergebniszahlen sind mit Toleranzbändern als Tests hinterlegt** (Standardfall, Trefferquote gegen CP-SAT, Rechenzeit,
  Rüstzeit-Härtetest; positive **und** negative Aussagen inklusive der Tatsache, dass ATC NICHT zuverlässig
  optimal ist); alle 5 Presets geprüft; AppTest-Rauchtests (Voreinstellung, jedes Preset, jeder Schritt auf
  beiden Vehikeln, Würfel-Knöpfe, Permalink-Grenzen inkl. ungültigem Vehikel, Extremwerte, Experimente auf
  Abruf, Footer, korrekt formatierte negative Prozent-Abstände); eigener Test für die ausblendbaren Regler
  (kein verwaister Widget-Zustand nach Permalink/Preset - von Anfang an eingebaut, siehe
  [[feedback_hideable_slider_desync_recurs_in_new_demos]]).

## Dateistruktur

| Datei | Zweck |
|---|---|
| `app.py` | Streamlit-App: Schritte, Ergebnis, 📐 Sweep, 🔬 Experimente, 🚧 Grenzen, Mathe |
| `wt_algorithm.py` | ATC, EDD/WSPT als falsche Regeln, CP-SAT (Kreis-Modell, ein Modell für beide Vehikel) |
| `wt_scenario.py` | Vehikel Neutral |
| `wt_scenario_logistik.py` | Vehikel Werkstatt/Logistik (Familien, Rüstzeit-Matrix) |
| `wt_constants.py` | Konstanten, Presets |
| `wt_evaluation.py` | Kennzahlen, Sweep, Optimalitäts- und Timing-Messreihe, Rüstzeit-Härtetest |
| `wt_presets.py`, `wt_visualization.py` | Permalink/Presets (inkl. `seed_widget`/`KEPT` für ausblendbare Regler), Plotly-Figuren (achsengesperrt) |
| `tests/` | CP-SAT gegen Vollaufzählung, Szenario und Auswertung, Aussagen der App, Presets, versteckter Widget-Zustand, AppTest |

## Lokal ausführen

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install -r requirements.txt
streamlit run app.py
```

## Tests ausführen

```bash
pip install -r requirements-dev.txt
pytest tests/ -v
```

---

Diese Demo ist Teil des Portfolios von [Sebastian Hanisch](https://sebastianhanisch.net) – Operations Research und Machine Learning ([Über mich](https://sebastianhanisch.net/ueber-mich.html)). Mehr zur Reihe: [Scheduling-Theorie: SPT bis RCPSP](https://sebastianhanisch.net/konzepte-klassische-scheduling-theorie.html).
