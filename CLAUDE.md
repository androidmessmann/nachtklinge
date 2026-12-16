# Nachtklinge – Projektnotizen für Claude

Antworte auf Deutsch, per du, gut verständlich: Der Besitzer ist kein Profi-Entwickler.

## Idee
Isometrisches Fantasy-Schleichspiel fürs Handy (später iOS/Android, zuerst im Browser über GitHub Pages).
Die Diebin **Ryn** (violetter Umhang, roter Schal) schleicht allein durch nächtliche Burgen. Die Wachen haben Sichtkegel. Spielerisch angelehnt an Commandos und die Einzelmissionen von C&C, aber ohne Namen, Figuren oder Optik daraus zu übernehmen.
Geldmodell: erste Missionen gratis, Kampagne als Einmalkauf (ca. 3,99 €).

## Feste Entscheidungen
- **Kein Zeitdruck, keine Zeitwertung.** Die Spieler sollen in Ruhe ihren eigenen Weg finden. Das Ende würdigt den gewählten Stil (Geist / Schattenjägerin / Sturmwind), statt zu benoten.
- **Grafikstil: stilisiertes 3D (Low-Poly)** mit fester Schrägansicht, echtem Mond- und Fackellicht, warmen Farben.
- Mechaniken:
  - Sichtkegel in Zonen: nah = sofort, mittel = auch im Dunkeln, fern = nur im Licht
  - Fackeln löschen, Steine werfen
  - Büsche zum Verstecken
  - Wachen bewusstlos schlagen; Bewusstlose werden gefunden und lösen Alarm aus

## Dateien
- `index.html` – **Hauptspiel in 3D** (three.js r128 von cdnjs, alles in einer Datei). Mission 1 „Der Burghof“ (22×16 Felder):
  - Garten mit Hecken im Westen, Käfig mit Bram am Bergfried im Nordosten, Flucht durchs Südtor
  - 4 Wachen, 6 Fackeln, Steine, Ausschalten, Ende mit Stilwertung
  - Mit `#test` in der Adresse gibt es `window.NK` für automatische Tests.
- `2d/index.html` – alter 2D-Prototyp (Canvas), nur noch als Referenz.
- `3d/index.html` – leitet auf die Hauptseite weiter (alter Link).
- Live: https://androidmessmann.github.io/nachtklinge/

## Rückmeldungen des Besitzers
- Mission 1 im 4. Versuch geschafft, 3 Wachen ausgeschaltet. Wenn man die Laufwege kennt, ist es leicht → Ausschalten soll einen Preis bekommen.
- Die 2D-Grafik wirkt „wie C64“ → deshalb der Umstieg auf 3D.
- Die erste 3D-Fassung war zu schwer: Der Besitzer kam nicht einmal an den Käfig. Deshalb wurde sie entschärft. Die Käfigwache steht jetzt mit dem Rücken zum Käfig, die Käfigfackel ist weg und die Nordpatrouille ist kürzer. Merke: **Mission 1 muss beim ersten Versuch machbar wirken**; es muss immer einen klar erkennbaren sicheren Weg geben.
- Danach war es zu einfach, weil die Wache dem Käfig nur noch den Rücken zukehrte. Der Mittelweg: Die Käfigwache hat einen festen Blickrhythmus (`seq` in GUARDS) – Hof 6 s, Westen 3 s, Käfig 3,5 s. Wer beobachtet, findet das Fenster; blindes Loslaufen wird entdeckt. Solche **erkennbaren Rhythmen** sind das bevorzugte Mittel, um Schwierigkeit fein einzustellen.
- **Abgenommen (16.12.2026):** Mit dem Rhythmus brauchte der Besitzer 3 Versuche – genau richtig für Mission 1. Diesen Stand als Maßstab nehmen; spätere Missionen nur langsam schwerer machen, damit niemand früh aussteigt.

## Erledigt (16.12.2026)
- 3D-Mission vollständig spielbar: Mauerwerk im Läuferverband, Hecken, Blumen, Glühwürmchen, Funken, Pfützen, Käfig mit Tür, Torhaus, Bram als Figur. Umrisse hinter Mauern und Bodenring unter Ryn.

## Nächste Schritte (Vorschlag)
1. Auf dem Handy testen (Leistung, Steuerung, Lesbarkeit).
2. Ausschalten verteuern: Bewusstlose wachen auf oder müssen versteckt werden; Bewusstlose tragen.
3. Figuren aufwerten (echte 3D-Modelle, z. B. Higgsfield 3D + Mixamo-Animationen).
4. Mission 2 mit neuen Elementen (z. B. Hunde, Schlüssel).
5. Idee des Besitzers (erinnert ihn an Thief): Fackeln aus der Ferne löschen. Eigene Umsetzung: **Wasserbeutel für Ryns Schleuder** (begrenzte Anzahl, wie die Steine). Keine Namen oder Begriffe aus Thief übernehmen.

## Arbeitsweise
Commits mit kurzer deutscher Beschreibung direkt auf `main` pushen. GitHub Pages aktualisiert sich dann in 1–2 Minuten.
