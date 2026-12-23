# Nachtklinge – Projektnotizen für Claude

Antworte auf Deutsch, per du, gut verständlich: Der Besitzer ist kein Profi-Entwickler.

## Idee
Isometrisches Fantasy-Schleichspiel fürs Handy (später iOS/Android, zuerst im Browser über GitHub Pages).
Die Diebin **Ryn** (violetter Umhang, violettes Mundtuch – **kein roter Schal mehr**, der gehörte zur alten 2D-Fassung) schleicht allein durch nächtliche Burgen. Die Wachen haben Sichtkegel. Spielerisch angelehnt an Commandos und die Einzelmissionen von C&C, aber ohne Namen, Figuren oder Optik daraus zu übernehmen.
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

- Ryn als echtes 3D-Modell: `models/ryn.glb` (Higgsfield/Meshy, Konzeptbild „Halbelfe mit violettem Mundtuch“, Job d8be8433…; Modell-Job 385fa566…). Clip: Sneaky_Walk_inplace. Textur auf 1024 px verkleinert (0,9 MB).
  - Stolperfallen bei Meshy-GLBs in three r128: Größe an `geometry.boundingBox` messen, nicht mit Box3.setFromObject (Skelett in cm unter 0,01-Knoten → sonst 70× zu groß). Textur-`encoding` auf Linear setzen, sonst zu dunkel. Umriss hinter Mauern per `SkinnedMesh` mit `skinning:true`.
  - Zusatzbewegungen: `models/ryn_idle.glb` (Idle, id 0), `models/ryn_run.glb` (Lean_Forward_Sprint_inplace, id 644) und `models/ryn_sneak.glb` (Cautious_Crouch_Walk_Forward_inplace, id 616 – ersetzt den Sneaky_Walk, dessen Schritte viel zu kurz waren), per `3d_rigging` auf das fertige Modell (je 8 Credits). Daraus nur Knoten + Animation behalten (`tools/animonly.py`: Mesh/Textur raus → 45–300 KB).
- Bram als 3D-Modell: `models/bram.glb` (Konzept 8c0ff86b…, Casual_Walk), dazu `bram_idle`, `bram_sit` (Chair_Sit_Idle_M, id 33 – dazu ein Schemel im Käfig, der unter seine Hüfte wächst) und `bram_run` (run_fast_2_inplace, id 658; Bram folgt Ryn immer im Laufschritt).
- Wache als 3D-Modell: `models/wache.glb` (Konzept 9059f67c…, Spear_Walk_inplace id 672), `wache_idle` (id 0), `wache_down` (Zusammensacken, Fall_Dead_from_Abdominal_Injury id 188). „Knock_Down“ (187) wirft die Figur durch die Luft – vom Besitzer verworfen. Der Speer ist ein eigenes Objekt an der rechten Hand, bleibt aufrecht.
- Gemeinsamer Figurenlader `loadChar` (alle 4 Wachen teilen ein Modell per SkeletonUtils.clone). Abspieltempo jedes Clips aus der gemessenen Fußgeschwindigkeit (`stride`) → kein Rutschen. Neue Modelle verkleinern mit `tools/shrink.py` (Textur 1024 px JPEG, ~1 MB).
- Vorschau der Meshy-Animationen ansehen, bevor Credits ausgegeben werden: GIF von `https://cdn.meshy.ai/webapp-assets/feature-demo/animation/preview/biped/<Name>.gif` laden und Einzelbilder vergleichen.

## Als Nächstes (vereinbart am 16.12.2026)
Licht als echte Spielmechanik – vom Besitzer gewünscht (Vorbild Thief, eigene Umsetzung):
- Bisher ist Licht nur binär (`lit()` in `sees()`: Licht = Sicht bis 6 Felder, dunkel = 3,4 und langsamer). Der Spieler merkt davon nichts, deshalb wirkt Fackellöschen nutzlos.
- Plan: Helligkeitswert je Stelle (Fackeln mit weichem Abfall, Mond, Mauerschatten) → steuert Sichtweite und Entdeckungstempo stufenlos; dunkle Ecken, in denen man fast unsichtbar ist.
- Sichtbarkeitsanzeige im HUD, die genau diesen Wert zeigt; Sichtkegel zeigen evtl. die tatsächliche Reichweite.
- Danach Wasserbeutel für die Schleuder (Fackeln aus der Ferne löschen) und Bodengeräusche.
- Am Handy getestet (16.12.2026): 3D-Modelle laufen und sehen gut aus.

Sicht umgebaut (17.12.2026, Rückmeldung von Testspielern: „im Kegel stehen ohne entdeckt zu werden“): `light(x,z)` 0..1 mit weichem Abfall um Fackeln; innerer Kegel `V_IN` = sofort entdeckt (~0,3 s), äußerer reicht `V_DARK` + `V_LIT`·Helligkeit, dort ~2 s (hell ~1 s, Rennen schneller). Kegel werden je Strahl so lang gezeichnet, wie die Wache dort wirklich sieht. Schwierigkeit von Mission 1 danach neu prüfen.

Schwierigkeit wählbar (17.12.2026, Tochter des Besitzers brauchte schon vorher ~45 min für Mission 1): „Entspannt“/„Normal“ auf Start-, Pause- und Endkarte, gespeichert in localStorage `nk-diff`. Entspannt: innen 1 s statt 0,3 s, außen halb so schnell, Reichweite −15 % (`vk()`), Verfolger langsamer (2,4 statt 2,9) und geben schneller auf.
Stein in Mission 1 entfernt (17.12.2026): Knopf versteckt, `SLING=false`; Steinwurf-Code bleibt für die Schleuder-Mission erhalten.

Entscheidungen des Besitzers (17.12.2026):
- **Stein aus Mission 1 entfernen.** Danach prüfen, ob Mission 1 ohne Ablenkung noch in ca. 3 Versuchen schaffbar ist.
- **Schleuder wird erst in Mission 3 gefunden** (siehe Kampagne; Kiste/Geschenk von Bram). Diese Mission ist nur mit der Schleuder lösbar.
- **Munition wahlweise:** 3 Steine (Ablenkung durch Geräusch) oder 3 Wasser-Tonkugeln (dünnwandige Tonkugeln mit Wasser, zerplatzen beim Aufprall → Fackel aus). Ersetzt die frühere Idee „Wasserbeutel“.
- Voraussetzung für Mission 2: Missionssystem (mehrere Karten, Missionsauswahl, Fortschritt im Browser speichern).

## Optik (17.12.2026)
- Pflaster: eine durchgehende Fläche mit `tex/pflaster.jpg` (Higgsfield-Bild 213e71b9, nahtlos, 1024 px), 2,5 Felder je Wiederholung, Helligkeit je Ecke leicht variiert, Moosschimmer an Mauern. Ersetzt die alten Stein-Klötzchen.
- Brunnen: `models/brunnen.glb` (Bild 960f116b → image_to_3d mit Textur, ohne Skelett, 30 Credits, Job 9466a014; mit shrink.py auf 1,4 MB), 1,9 hoch, 45° zur Kamera gedreht. Bis zum Laden steht die alte Ersatzform.
- Gleiches Verfahren für weitere Objekte möglich (Kisten, Fässer, Fackeln): Bild auf hellgrauem Grund → image_to_3d (30 Credits) → shrink.py.

## Missionssystem (17.12.2026)
- Alle Missionen stehen in `MISSIONS` oben im Skript: `name`, `story` (kursive Einleitung), `text`, `obj` (Ziele vor/nach Befreiung), `freeMsg`, `exitHint`, `win`, `outro` (Satz zur nächsten Mission), `map`, `guards`, `trees`, `ff` (Glühwürmchen-Bereich), `decor()` (eigene Deko), `sling`. `soon:true` = in der Übersicht als „kommt bald“.
- Eine Mission pro Seitenaufruf: Wechsel über `goMission(n)` → `?m=n` (Szene muss nicht abgebaut werden; Modelle kommen aus dem Browser-Cache).
- Fortschritt in localStorage `nk-done` ({"1":true}), zuletzt gespielt `nk-last`. Mission n spielbar, wenn n−1 geschafft (mit `#test` alle).
- Ohne `P` in der Karte startet Bram befreit neben Ryn (für Mission 2).

## Mission 2 „Der Nachtwald“ (17.12.2026, vom Besitzer abgenommen)
- **Abgenommen (17.12.2026):** Mit Torwache 3 Versuche (2× auf der Flucht einer anderen Wache in die Arme gelaufen) – „so kann es bleiben“. Diesen Stand als Maßstab für Mission 2 nehmen.
- Karte 28×22 aus `tools/waldkarte.py` (Zufall mit festem Startwert, prüft Erreichbarkeit). Drei Routen: West (Mondlichtung), Mitte (am Lager vorbei), Ost (Mondlichtung), alle treffen sich vor dem Dorf im Südosten (Ausgang E).
- Neue Kartenzeichen: Y Baum, p Pfad, O Fels, A Zelt, F Lagerfeuer (Licht, nicht löschbar). `floor:'forest'`, `grass` (Bodenfarbe), `moons` (Mondlichtungen, Helligkeit 0,55).
- Wachen mit `lamp:true` tragen eine Laterne in der linken Hand: Licht voll bis 2,5 Felder, aus bei 6 → sie sehen ca. 5 statt 4,2 Felder weit. Lagerwache ohne Laterne mit Blickrhythmus (5 s Pfad / 3 s Norden / 3 s Westen).
- Bäume als Sammelobjekte; zwischen Ryn und Kamera werden sie ausgestanzt (Shader in `seeMat`), Schatten bleibt. Im Wald liegen Sichtkegel über allem (kein Tiefentest), Wachen bekommen einen Umriss hinter Bäumen.
- Bram startet befreit. Mission 3 „Die Schmiede“ steht als „kommt bald“ in der Liste.
- **Erster Test des Besitzers (17.12.2026): fast zu einfach** – nach 2× Erwischtwerden durch. Man konnte die Laternenwachen einfach von hinten verfolgen und niederschlagen. Daraufhin:
  - Westwache ist ein **Zweier-Suchtrupp**: Begleiter (`follow:0`) folgt mit ~1,3 Feldern Abstand und schaut auf den Anführer → wer den Anführer niederschlägt, wird sofort gesehen. Lösung für Könner: erst den Begleiter, bevor der Anführer sich umdreht.
  - Laternenwachen **drehen sich im Takt um** (`back`: West 8 s, Ost 7 s, Dorf 9 s Gehen, dann 2,2 s nach hinten leuchten).
  - Ziel: etwas mehr Versuche als Mission 1 (dort 3).
- **Zweiter Test (17.12.2026):** West-Route 2× nicht geschafft, dann Ost-Route: Lagerwache ausgeschaltet und einfach durchgelaufen. Auf Wunsch des Besitzers **Torwache am Dorfausgang** (25.5,19.5) zwischen den Fackeln: Blickrhythmus Straße West 4 s / schräg Wald 3 s / Norden 3 s; jede Anlaufrichtung ist in genau einer Phase bewacht.
- Testhilfe: mit `#test` gibt es `NK.step(n)` = n×0,05 s Spielzeit im Zeitraffer (Vorschau-Tab läuft sonst sehr langsam).
- Noch offen: Schwierigkeit vom Besitzer prüfen lassen (Ziel: nur leicht schwerer als Mission 1); hohes Gras; Texttafel mit Bild zwischen den Missionen.

### Mission 2, 2. Fassung mit Baumweg (23.12.2026, vom Besitzer abgenommen)
- Anlass: Besitzer und Tochter finden alle Missionen „prima, außer dem Nachtwald … langweilig“. Konzept angenommen („Ja, das finde ich gut“), ausdrücklich **ohne** Ryn/Bram-Wechselknopf (bleibt Besonderheit von Mission 9). Alte Fassung: Commit c6fdedb.
- Karte jetzt 28×25 (`tools/waldkarte.py`): Schlucht (Zeichen `%`, Reihen 13–15) quer durch den Wald, `=` Klappbrücke, `1` Kletterbaum, `!` Seilpfosten. Werte in `canopy:{…}`, Code in den Blöcken „Baumweg über die Schlucht“ (`canTile`, `canBuild`, `canDraw`; Ablauf `canTap`, `upCan`, `canBram`).
- Ablauf: Kletterbaum antippen → Bram duckt sich in den Busch (`S.bw='wait'`, dort findet ihn niemand) → Ryn von Krone zu Krone (Krone völlig sicher, Ast sichtbar, aber nur halb so schnell entdeckt) → Seil lösen → Kamerafahrt, Brücke kracht, Geräusch 7 Felder → Knopf `#ruf` „Bram rufen“. Kehrt Ryn vorher zurück, folgt Bram wieder.
- Büsche sind in dieser Mission so sicher wie ein Bett (Laternen laufen dicht vorbei); am Versteck duckt sich Bram neben Ryn mit. Torwache schaut jetzt auch 5 s zum Dorf.
- Messung Normal blind (20 Startzeiten): Äste 100/80/90 %, Abstieg 80, Seil 75, Rufen 90, Weg zum Dorfrand 70, an der Torwache vorbei 20 (Fenster ~6 s, der kniffligste Teil), Ausgang 85. Entspannt 73–100 %. Alle drei Nordwege mit Abwarten durchspielbar. `tools/waldtest.js`: `seg2`, `wer2`, `sitz2`, `runde2`, `fuzz2`.
- Lehre: Hohe Kronen verdecken Dinge schräg dahinter (etwa 2 Felder nach Nordwesten) – wichtige Ziele nie dorthin stellen.
- **Test des Besitzers (23.12.2026):** „nicht super schwer, aber deutlich unterhaltsamer als vorher. Gefällt mir gut“ – nur einmal erwischt (Wache drehte sich beim Sprung zwischen zwei Bäumen um). Bleibt so. Ideen für später: Nebel, Suchhund.
- Mission 9 hat der Besitzer am 23.12.2026 auf Normal geschafft („Dieses Mal hat alles gepasst“).

## Bildtafeln (17.12.2026)
- `img/burghof.jpg`, `img/wald.jpg`, `img/dorf.jpg` (Higgsfield Seedream, je ~1,5 Credits, Ryn-Konzept d8be8433-6257-44ff-ba56-2f3e4b387cce und Bram-Konzept 8c0ff86b-7f1e-4a5a-93f5-2870652c8f27 als Vorlage; Jobs 726064d6 / b4c94e6e / 5f7bf794; auf 960 px JPEG verkleinert).
- In `MISSIONS`: `img` = Bild oben auf der Startkarte, `outImg` = Vorschau auf die nächste Mission auf der Siegkarte (Burghof → Wald, Wald → besetztes Dorf).
- Neue Tafeln: gleicher Weg, Prompt „Stylized low-poly 3D game art, cinematic night scene …“ mit beiden Konzeptbildern als Referenz, 16:9.
- Ryn im Prompt **ohne roten Schal** beschreiben (nur violetter Umhang mit Kapuze, violettes Mundtuch). `img/turm.jpg` zeigt noch einen roten Schal – vom Besitzer trotzdem abgenommen („sieht gut aus“).

## Mission 3 „Die Schmiede“ (17.12.2026, vom Besitzer abgenommen)
- Karte 26×20 aus `tools/dorfkarte.py` (prüft Erreichbarkeit). Ryn allein (`solo:true`, Bram unsichtbar, Ausgang zählt erst mit Schleuder). Start Südwest, Werkstatt mit Truhe im Osten, Sperre im Norden.
- Neue Kartenzeichen: X Haus (jedes X-Rechteck wird ein Fachwerkhaus, wird zwischen Ryn und Kamera durchsichtig), U hohe Fackel (nur mit Wasserkugel löschbar), Q Truhe, N Amboss, V Wachturm. `floor:'village'` = wie Wald (Gras, Kegel über allem), `l` wird im Dorf zur Holzpalisade.
- Schleuder: `sling:true`; mit Truhe in der Karte erscheinen die Knöpfe erst beim Öffnen (Ryn läuft dicht an die Truhe). Zwei Knöpfe: Stein (Q) = Geräusch 5,2 Felder; Wasser-Tonkugel (E) = rastet auf die nächste brennende Fackel ein und löscht sie. Je 3 Stück, Reichweite 7,5.
- Turmwachen (`tower:true`): stehen 1,25 hoch, nicht erreichbar; bei Geräusch schauen sie 4 s in diese Richtung; wenn sie Ryn entdecken → sofort verloren („ins Horn gestoßen“).
- Gelöst wird die Sperre so: beide hohen Fackeln mit Wasser löschen (Türme stehen ~5 Felder weg und sehen die Lücke dann nicht mehr), dazu evtl. die Straßenfackel bei (17,9) per Hand. Alternative: zwei Steine so werfen, dass beide Türme wegschauen, dann rennen.
- Dorfwachen: Werkstattposten mit Rhythmus (West 5 s / Süd 3 s / Nord 3 s), Runde um den Brunnen, Dorfstraße bis vor die Türme, Runde um die Werkstatt (alle mit `back`).
- Startbild ist `img/dorf.jpg`; Mission 4 „Der Turm“ steht als „kommt bald“ in der Liste.
- **Erster Test des Besitzers (17.12.2026):** im 2. Versuch geschafft. Erster Eindruck: „das Dorf ist total hell“, aber Fackellöschen macht gut Dunkelheit. Hohe Fackeln mit der Schleuder gelöscht – „dann ist es easy“. Vorschlag Laternenwache an der Sperre wurde **abgelehnt – Mission 3 bleibt so (abgenommen 17.12.2026)**: Der Besitzer hat den 2. Versuch sehr vorsichtig gespielt und Laufwege lange beobachtet; er hält sie deshalb nicht für zu leicht. Idee Laternenwache für später aufheben (z. B. Mission 4/5).

- **Feinschliff (18.12.2026):** Besitzer: In der Werkstatt erkennt man zu wenig Schmiede, der Amboss sah merkwürdig aus; Tochter hatte nicht gelesen, dass die Schleuder in der Truhe liegt, und wurde mehrmals an den hohen Fackeln erwischt. Jetzt:
  - Neues Kartenzeichen **M = Esse** (statt Kiste bei 22,12; gleiche Regeln wie Kiste): gemauerter Herd mit glühender Kohle, Rauchfang, Kamin mit Rauch, Blasebalg, Funken (`forge`/`forgeUpd`). **Nur Optik, kein Spiel-Licht** – Schwierigkeit unverändert.
  - Amboss neu (`anvilGeo`): Seitenprofil als Form ausgezogen (Füße, Taille, Bahn, spitzes Horn), auf Holzklotz, quer zur Kamera, Hammer obenauf.
  - `smithy()` in `decor`: Werkzeugbrett (Hämmer, Zangen, Hufeisen) an der Nordmauer, Schild mit goldenem Amboss am Eingang.
  - Truhe: goldene Lichtsäule + aufsteigendes Funkeln, pulsierender Schein (`chestUpd`), bis sie geöffnet ist. **Goldener Pfeil am Bildrand** (`#chestArrow`), solange die Truhe nicht im Bild ist. Beim Start Hinweis „Zuerst die Schleuder holen …“. Kommt Ryn ohne Schleuder näher als 6 Felder an eine hohe Fackel: „Halt! Ohne Schleuder …“ (einmal je Annäherung, `S.slingWarn`).

## Mission 4 „Der Turm“ (17.12.2026, entschärft und abgenommen am 18.12.2026)
- Karte 24×20 aus `tools/turmkarte.py`. Ryn allein (`solo`), Schleuder ab Start (`sling`, keine Truhe). Ein- und Ausgang: Mauerloch (E) im Südwesten. Ziel: Grundriss der Burg oben auf dem Wachturm (`S.got`, danach zurück zum Mauerloch).
- Neue Kartenzeichen: Z hoher Turm (Höhe 6, `WH.Z`), L Kletterstelle am Turmfuß. `wallTorch(x,z,y,out)` = Wandfackel in beliebiger Höhe (nur mit Wasserkugel löschbar); Fackeln haben jetzt `fy` = Flammenhöhe (Zielpunkt der Wasserkugel).
- Klettern (`startClimb`/`upClimb`): Kletterstelle antippen → Haken + Seil, hoch 1,3 Felder/s, runter 2 Felder/s. Am Seil nicht versteckt, kein Fliehen: Sobald eine Wache sie am Seil voll entdeckt → verloren. Vor heller Wand (Licht > 0,4) wird sie 1,6× schneller entdeckt. Oben ist sie in Deckung, nimmt den Grundriss automatisch und kann die Schleuder benutzen; Tippen = wieder runter. Kamera hebt sich mit (target.y).
- Wachen: Gerüstwache (`tower`, 3,8 Felder von der Wand) mit Rhythmus Turmwand 4 s / Süden 4 s / Westen 3 s – geklettert wird, wenn sie wegschaut (sieht die Wand auch im Dunkeln, nur langsamer). Hofpatrouille unter dem Turm, Südpatrouille, Laternenwache im Osten, Posten in der Hofmitte.
- Messung (Zufallsstart des Kletterns, 2 min Spielzeit): hell 36 % / dunkel 59 % der Startzeitpunkte gehen gut; mit Beobachten des Rhythmus deutlich mehr.
- **Erster Test des Besitzers (17./18.12.2026): viel zu schwer.** Über 10 Versuche, nie bis zum Turm gekommen; zweimal alle Wachen bis auf zwei ausgeschaltet, dann jedes Mal von der Gerüstwache gesehen (damals = sofort verloren). Dazu „Tippen reagiert nicht mehr richtig, Ryn läuft genau in Wachen rein“ – „Ich könnte verzweifeln“. Daraufhin (18.12.2026):
  - Gerüstwache ohne Horn (`horn` nur noch bei den Türmen in Mission 3): Entdeckt sie Ryn am Boden, ruft sie die anderen (`towerCall`: Alarm, Wachen im Umkreis 10 gehen nachsehen) – verloren ist man nur noch am Seil.
  - Posten in der Hofmitte entfernt, Südpatrouille weg vom Mauerloch (Start war bei sofortigem Loslaufen tödlich), 3 Büsche mehr auf dem Weg zum Turm.
  - Simulation (Schleichweg West → Turm, 30 Startzeitpunkte): 20× ungesehen, 1× gefasst.
- **Tippen überarbeitet (18.12.2026, gilt für alle Missionen):** Wache antippen greift nur noch an, wenn sie höchstens 4,5 Felder entfernt ist (vorher stürmte Ryn bei jedem Tipp in Wachennähe los – vermutlich der Hauptgrund für „läuft in Wachen rein“); Verfolgung bricht ab, wenn die Wache > 6 Felder wegläuft. Tipp außerhalb des roten Zielkreises bricht das Zielen ab und Ryn geht normal dorthin (vorher passierte nichts). Kartenverschieben erst ab 14 statt 9 Pixeln Daumenbewegung. Zielring-Farben: lila schleichen, orange rennen, rot Angriff.
- **Tipp-Versatz am Handy (18.12.2026):** Besitzer: Ryn läuft immer ca. 2 Felder höher als angetippt, auch der Zielring sitzt daneben. Ursache: Umrechnung Bildschirm→Spielfeld nutzte `innerWidth/innerHeight`, am Handy ist das Spielfeld (fixed, 100 %) aber wegen Adressleiste/Toolbar anders groß bzw. verschoben. Jetzt rechnen `ground()`/`scr()` über `cv.getBoundingClientRect()`, `resize()` nimmt die Spielfeldgröße und läuft auch bei `visualViewport`-Änderungen und wenn sich die Größe im Bild ändert; verrutschte Seite wird zurückgescrollt; Tipp zählt an der Aufsetzstelle des Fingers; Doppeltipp-Zoom der Seite aus (`touch-action:manipulation`). Getestet mit künstlich verschobenem, zu hohem Spielfeld: Tipps landen genau.
  - **Vom Besitzer bestätigt (18.12.2026):** Tippen funktioniert jetzt, Mission 4 am PC-Browser und am Handy gespielt – „geht“.
- **Abgenommen (18.12.2026):** Nach der Entschärfung im 3. oder 4. Versuch geschafft. Gescheitert ist der Besitzer vorher daran, zu früh heranzuschleichen – die Wache drehte sich genau dann zu ihm (Rhythmus wirkt wie gewollt). Diesen Stand als Maßstab für Mission 4 nehmen: etwas schwerer als Mission 1–3 (je 2–3 Versuche).
- **Planstube im Turm (18.12.2026, Idee des Besitzers: „Warum liegt der Plan einfach oben auf dem Turm rum?“):** Turm jetzt 7 hoch (`WH.Z`). `towerRoom()` (über `towerRoom:{sill:5.3}` in der Mission): Bogenfenster in der Turmwand über der Kletterstelle (Loch in der Wandfläche, `ARCHF`), dahinter eine kleine Kammer im Kerzenschein mit Truhe (darauf der Grundriss), Kisten mit gerollten Plänen. Das Seil endet am Fenstersims, Ryn steht oben rechts im Fenster (dort in Deckung wie vorher). Spielablauf unverändert, nur 1,3 Felder kürzeres Seil.
- Bildtafel `img/turm.jpg` (Higgsfield-Job 39601fbc…), auch Vorschau nach Mission 3. Klettern nutzt vorerst die Schleich-Animation; eine echte Kletter-Animation (Meshy, Kategorie Climbing, 8 Credits) wäre ein möglicher nächster Schritt.

## Mission 5 „Zurück in die Burg“ (18.12.2026, 2. Fassung – noch nicht vom Besitzer getestet)
- Karte 20×16 aus `tools/burgkarte.py` (prüft: Schreibstube nur mit geknackter Tür erreichbar). Ryn allein (`solo`), Schleuder ab Start. Küche mit Küchentür (Start/Ausgang) im Südwesten, Halle mit Tafel in der Mitte, Teppich-Gang im Norden, Schreibstube im Nordosten, Lagerkammer im Osten. Ziel: Notizen vom Schreibtisch des Vogts (`DESK`, `S.got`), zurück zur Küchentür.
- Neue Kartenzeichen: w niedrige Innenwand (1,2), ~ Teppich (Rennen macht dort kein Geräusch, leise Schritte), v Vorhang-Nische (Versteck wie Busch), d verschlossene Tür (`DOORS`), b Bücherregal, t Tisch, h Schreibtisch (2 Felder). Zinnen nur noch auf Mauern über 1,5 hoch.
- **Schloss-Minispiel** (eigene Idee, `openLock`/`tryPin`/`lockTick`): Tür antippen → Ryn geht davor, dunkle Tafel verdeckt das Spielfeld. 3 Stifte wippen nacheinander (0,42/0,52/0,62 Wippen pro s), Tippen (oder Leertaste), wenn der leuchtende Stift die goldene Linie berührt (Toleranz 0,09, Entspannt 0,13). Daneben: leises Klacken = Geräusch 2,2 Felder. Eingerastete Stifte bleiben beim „Zurückziehen“. Das Spiel läuft weiter: roter pulsierender Rand + Text, wenn eine Wache näher als 7 Felder ist oder Verdacht schöpft; bei Alarm springt Ryn automatisch weg.
- **Ritter** (`knight:true`): gleiche Figur, größer (1,64), helle Rüstung (`knightLook`), Schild-Zeichen über dem Kopf, 20 % langsamer, schmalerer Blick (`KHA` 0,42 statt 0,6). Schritte: dumpfer Stiefel + mattes Scheppern der Rüstungsplatten (`kstep`, 18.12.2026 umgebaut – vorher zu hell, „wie ein Stahlnagel in Beton“) und zeigen bis 10 Felder einen grauen Ring. Angreifen → Klang (`clang`), sofort verloren. Läuft den Gang ab und schaut alle 7 s zurück.
- Weitere Wache: Runde um die Tafel in der Halle (dreht sich alle 9 s um). Ein Posten in der Halle wurde beim Testen wieder entfernt (zusammen mit dem Ritter war der Weg kaum schaffbar).
- Wandfackeln im Gang (nur Wasserkugel). Die Fackel neben der Tür verrät Ryn beim Knacken → Hinweis im Missionstext. Messung mit Bot, der auf den Ritter wartet und 8 s knackt: Fackel brennt 6/20 Startzeitpunkte, Fackel gelöscht 20/20.
- Bildtafel `img/burg_innen.jpg` (Higgsfield-Job b20be460…; am 18.12.2026 nachbearbeitet, Job 0eb139c4…: Besitzer bemerkte zwei Schlösser an der Tür – jetzt steckt der Dietrich im einzigen Schlüsselloch), auch Vorschau nach Mission 4. Mission 6 „Das Burgfest“ steht als „kommt bald“ in der Liste.
- **Erster Test des Besitzers (18.12.2026): im 1. Versuch geschafft – „sehr einfach“, „sehr kurz“.** Die Tafelwache rechnete nicht mit jemandem aus der Küche (sofort ausgeschaltet), beide Gangfackeln leicht weggeschossen, Stifte gingen schnell, Ritter in der Schreibstube abgewartet. Raum unter der Schreibstube ungenutzt. **Ideen des Besitzers:** Tür von innen schließen müssen, sonst sieht der Ritter die offene Tür und kommt nachsehen; mehr Räume; evtl. eigenes 3D-Modell für den Ritter (noch offen, kostet Credits). Umbau (18.12.2026):
  - Karte 26×18 (neue `tools/burgkarte.py`): Küche mit Herdfeuer (Start) → Speisekammer mit Vorratswache (Durchgang in den Westteil des Gangs, wo der Ritter wendet) oder Halle mit Tafel → langer Gang (Ritter, 18 Felder, schaut alle 8 s zurück) → Schreibstube. Zweiter Weg: Wachstube (früher ungenutzter Raum) mit Posten am Tisch (Rhythmus Dienstbotentür 4 s / Hallentür 3 s / Süden 3 s) → **Dienstbotentür mit 4 Stiften** (`locks:{'22,7':4}`).
  - **Türen:** geknackt = `unl`; Knopf „Tür öffnen/schließen“ (`#doorb`) erscheint dicht an einer geknackten Tür. **Offene Türen bemerken Wachen** (`doorNotice`: im Blickfeld, bis 7 Felder) und gehen in den Raum nachsehen. Bot-Test: Tür offen gelassen → 15/15 erwischt; geschlossen → 15/15 durch (bei perfektem Abwarten).
  - **Schloss schwerer:** Stifte wippen schneller (0,5–0,98/s), Toleranz 0,08 (Entspannt 0,12); daneben getippt → ein eingerasteter Stift fällt zurück (nicht bei Entspannt). Warnrand reagiert auf stehende Wachen nur, wenn sie in Ryns Richtung schauen („Jemand schaut in deine Richtung!“).
  - Tafelwache läuft dicht an der Küchentür vorbei und dreht sich alle 5 s um; Fackel neben der Küchentür.
- **Zweiter Test (18.12.2026): wieder im 1. Versuch.** Haken: Über die Dienstbotentür (Wachstube) umging man den Ritter ganz – Posten ausgeschaltet, dann alle Zeit der Welt fürs Schloss. Gang und Halle wurden unwichtig. Das neue Schloss ist „deutlich kniffliger“; mit Ritter im Nacken evtl. gar nicht schaffbar. Daraufhin:
  - **Dienstbotentür von innen verriegelt** (`locks:{'22,7':{bar:[0,-1]}}`, `unbar`): von außen nur Hinweis, von innen Riegel zurückschieben → Fluchtweg durch die Wachstube. Hinein nur durch die Gangtür am Ritter vorbei.
  - Schloss etwas gnädiger: Toleranz 0,085; zurückfallende Stifte nur noch bei Meisterschlössern ab 4 Stiften (für spätere Missionen).
- **Dritter Test (18.12.2026): im 1. Versuch, „finde es aber ok“** (Ritter im Gang musste diesmal umgangen werden). Tür von innen schließen klappte nicht – vermutlich wurde der Knopf am Handy aus der vollen unteren Leiste gedrückt bzw. die Tür selbst angetippt. Jetzt: **offene, geknackte Tür antippen = Ryn stellt sich auf ihrer Seite davor und schließt sie**; Knopf „Tür schließen/öffnen“ groß und mittig über der unteren Leiste; Hinweis, wenn Ryn selbst in der Tür steht. Mission 5 damit vom Besitzer als ok eingestuft (leicht, aber in Ordnung).

## Mission 6 „Das Burgfest“ (22.12.2026; 23.12.2026 mit Bildtafel und echten Figuren fertig gebaut, auf Normal geschafft)
- Konzept vom Besitzer angenommen („Ja, Rohfassung bauen“). Mit `beta:true` freigeschaltet = „Vorschau“ in Missionsliste, Hauptmenü und auf der Schlusstafel von Akt 1 (`#actnext`). `beta:true` (= „Vorschau“) am 23.12.2026 entfernt.
- Karte 28×19 aus `tools/festkarte.py`. Runde: Küche (Start SW) → Gesindestube (Kleiderschrank `k`) → verkleidet durch den Festsaal → Dienergang (N) → Vorhang `(15,3)` genau hinter dem Rednerplatz → zurück durch den Dienergang → Riegeltür `(4,3)`, nur von Norden zu öffnen → Stube → Küche. Zweiter Weg: Aufgang zum Podium am Kamin, oder Galerie im Osten (Ritter). Neue Zeichen: `k` Kleiderschrank, `g` Geländer. Vorhänge `v` sind in dieser Mission auch blickdichte Durchgänge.
- Alles Festliche steht im Block „Burgfest (Mission 6)“ und in `fest:{…}` der Mission (hall, forbid, ward, stops, lines, guests).
- **Verkleidung** (`S.disg`, `masked`): Wachen und Gäste beachten Ryn nicht, außer sie rennt, steht in einem verbotenen Bereich (rot schraffiert, `forb`), drückt gerade den Schlüssel oder wurde eben erkannt (`S.blown`, 10 s). Verkleidet keine Schleuder, kein Knüppel, kein Fackellöschen. Runder Knopf `#dress` = an-/ablegen, nur unbeobachtet. Ohne Kleid im Saal schreien Gäste (`festCall`). Nach dem Abdruck ist das Kleid weg (jemand vermisst es) → Rückweg ungesehen.
- **Vogt** (`VOGT`, `upFest`): Tafel 9 s → Kamin 7 s → Rede 12,6 s; in der Rede schauen alle zu ihm, 5 s Saal / 2,6 s zum Weinbecher (sieht dann hinter sich; „?“ gut 1 s vorher) / 5 s Saal. Knopf `#press` hinter ihm: 6,8 s Drücken (Entspannt 4,5), Fortschritt bleibt. `shield`: Was hinter seinem Rücken geschieht, sieht von vorn niemand.
- **Bewusstlose wachen auf** (`wake:45`, `wakeTick`), letzte 8 s blinkt „?“; gefunden → nach höchstens 8 s wach. Gilt in der ganzen Mission.
- Geschichte: Der Vogt nennt in der ersten Rede die frühere Besitzerin des Diadems, **Liora**; Ryn kennt den Namen (Andeutung, wer sie ist, bleibt offen).
- Figuren (Gäste, Vogt, Magd) = `bakeFig`: einfache Formen, je ein Netz mit Eckfarben → nur ein Zeichenaufruf je Figur. Zeichenaufrufe gesamt ~100. Ersatz durch echte Modelle (Vogt, 2 Gäste, Verkleidung; grob 150–200 Credits) erst, wenn die Mission Spaß macht.
- Messung (Startzeitpunkte über 60 s, blind losgelaufen): je Abschnitt 40–70 % gut, nächstes gutes Fenster nach wenigen Sekunden. Erste Fassung war am Anfang zu hart (Küche) → Vorhang-Durchgang `(3,10)`, Posten schaut 5 von 11 s nach Süden. Podium war ohne Geländer in 94 % einfach überquerbar.
- **Erster Test des Besitzers (22./23.12.2026, spät abends):** Normal etwa 15–20 Versuche, „an irgendwelchen Kleinigkeiten“, sehr oft an der offenen Riegeltür zur Gesindestube (bekam sie nicht zu, Wache sofort alarmiert). Entspannt im 2. Versuch geschafft. Daraufhin:
  - Riegeltür: Ryn huscht nach dem Öffnen von selbst hindurch und zieht sie hinter sich zu (`doorAuto`, nur Mission 6); in den ersten 3 s fällt sie niemandem auf. Neues Versteck `(0,4)` gleich neben der Tür.
  - Stubenwache geht nur noch östlich vom Tisch auf und ab, Küchenposten schaut 6,5 von 12 s nach Süden, Dienergang-Wache dreht sich nur alle 11 s um.
  - Messung vorher → nachher: Nische–Tür–Versteck 55 → 80 %, Versteck–Küchenvorhang 48 → 100 %, Küchenvorhang–Schrank 45 → 100 %; Küche (Start, Ausgang) und Dienergang unverändert 50–60 %. Lehre: viele Abschnitte hintereinander summieren sich – ruhige Strecken einplanen.
  - Idee, noch nicht entschieden: Zwischenspeicher nach dem Wachsabdruck.
- **Zweiter Test (23.12.2026, mit echten Figuren): auf Normal direkt geschafft.** Am Ende von der letzten Wache gesehen und hinausgerannt („Entkommen!“, Stil Sturmwind). Kannte die Laufwege aber schon aus 15–20 Versuchen; wie schwer sie für neue Spieler ist, müssen andere Tester zeigen.
- **Besitzer (23.12.2026):** „darf ruhig auch mal was kniffliger sein“ → Schwierigkeit bleibt, **kein Zwischenspeicher**. Freigabe für Bildtafel, 3D-Modelle und Schlag.
- **Bildtafel** `img/fest.jpg` (Job 65445345…). Nur ein Schlüssel im Bild (Lehre aus Mission 5).
- **Echte Figuren (23.12.2026, zusammen 158 Credits, danach 309 übrig):** `vogt.glb` (Konzept eb2ec6ed…, Modell 32f20667…, Clip Talk_Passionately), `magd.glb` = Ryn verkleidet (65ddc10c… / b5eb72b6…, Walking_Woman), `dame.glb` (20e7b20a… / d3b590b8…, Talk_with_Hands_Open), `herr.glb` (40e65ce4… / 02111070…, Talk_with_Right_Hand_Open). Die `bakeFig`-Figuren bleiben als Ersatz, bis die Modelle geladen sind.
  - Gäste: grünes Gewand wird je Gast in der Textur umgefärbt (`tintMap`: nur grüne Pixel) → aus 2 Modellen 10 verschiedene Gäste. Für weitere Figuren wieder ein kräftiges Grün im Konzeptbild verwenden.
  - `restFrom`: Ruhehaltung aus dem stillen Ende des Rede-Clips. Der normale „Idle“ hat breite Beine und sieht unter langen Gewändern krumm aus.
  - `tools/retarget.py` überträgt vorhandene Clips auf neue Figuren (spart je 8 Credits): Vogt-Gehen von Bram, Magd-Rennen von Ryn, Magd-Stehen von der Dame.
  - Tablett der Magd (`trayArms`), beim Wachsabdruck weg; Schlüssel des Vogts ist ein eigenes goldenes Teil hinten am Gürtel.
  - `tools/figurenschau.js`: im Testmodus laden, dann `shot(x,z,zoom)` / `freeze` / `air` für Nahaufnahmen.

## Knüppelschlag (23.12.2026, Idee eines Freundes, vom Besitzer gewünscht; alle Missionen)
- Ryn holt mit einem kurzen Holzknüppel aus und schlägt einmal zu (`blowUpd`, 0,62 s), ohne eigenen Clip und **ohne Credits**: Arm per `aimBone`, leichte Drehung des Oberkörpers. Kein Ninja-Salto.
- Spielregeln unverändert: Wache zählt sofort als ausgeschaltet, sackt aber erst beim Treffer zusammen (`hitAt`, `fell(g)`, 0,2 s), dann auch der dumpfe Schlag.

## Mission 7 „Die Kaserne“ (Rohfassung 23.12.2026, `beta:true` = „Vorschau“, Test läuft)
- Konzept angenommen. **Entscheidung des Besitzers (23.12.2026): „Nein, nur schleichen“** – kein Niederschlagen (`nohit`), Tipp auf eine Wache erklärt den Grund. Plan wird abgeschrieben, nicht gestohlen.
- Karte 26×18 aus `tools/kasernenkarte.py`. Runde: Waschküche (Start SW) → Schlafsaal (N) → Wachstube mit Würfelspielern (O) → Hauptmannsstube (NO) → Wachstube → Waffenkammer → Riegeltür `(7,14)` (nur von der Waffenkammer aus) → Waschküche. Zurück durch den Schlafsaal geht auch.
- Neue Zeichen: `e`/`f` belegtes Bett (Kopf/Fuß), `s` leeres Bett (Versteck), `_` knarrende Diele, `r` Rüstungsständer. Mission 6 nutzt `v` als blickdichten Durchgang, hier ist es wieder eine normale Nische.
- Alles steht im Block „Kaserne (Mission 7)“ und „Kaserne: Schlafende, Dielen, Abschreiben“ (`SLP`, `hear`, `wakeUp`, `plankStop`, `upBarr`, `barrDraw`) und in `barracks:{…}`.
- **Geräusche:** Diele ohne Deckung = Knarren 3,6 Felder. 1. Mal → Schläfer „?“ (6 s), 2. Mal → wach (8 s, Alarm); sieht er Ryn 1,8 s lang → verloren, im Bett ist sie sicher. Schnarcher alle 8 bzw. 9 s für 3,8 s (Kreis 5 Felder), Würfelspieler jubeln alle 12 s für 5 s (Kreis 6). Im Kreis ist nichts zu hören, auch Rennen nicht. Rennen neben Rüstungsständern: 5,5 Felder.
- **Ryn hält vor Dielen von selbst an** (auch vor der Stubentür statt mitten darin); der nächste Tipp führt sie hinüber.
- Hauptmann (`captain`, Laterne, rötlicher Rock): 9 s am Schreibtisch, dann Runde durch den Schlafsaal; die Stube ist rund 35 s leer. Abschreiben 12 s (Entspannt 8), Fortschritt bleibt.
- Messung mit Bot auf Normal (Startzeitpunkte über 60 s, blind losgelaufen): Schlafsaal 88/42/81 %, Nische 44, in die Stube 27, Schreiben 52, zurück zum Vorhang 46, Südnische 81, Waffenkammer 88, Tür 96, Ausgang 100 %. Ganze Runde lösbar; ohne Warten 0 von 40 bis zum Plan. Erste Fassung war in der Wachstube unlösbar → Nischen `(20,5)` und `(20,17)`, leeres Bett an der Saaltür, Würfelspieler schaut nach Nordosten statt auf die Stubentür.
- Geschichte: „Zelle unter der Burg – Zutritt nur für den Vogt selbst“ → Mission 8 „Die Kanäle“ (`soon`), Andeutung Liora (offen).
- **Erster Test des Besitzers (23.12.2026): über 10-mal erwischt**, immer in der Wachstube beim Huschen in die Nische `(20,5)`: „rennt vor dem Vorhang noch einen Bogen“, Zeitfenster knapp. Ursache war das Antippen: Tipps auf den oberen Teil des Vorhangs landeten auf dem Boden dahinter (9 von 15 daneben, teils durch die Stubentür). Jetzt:
  - `HIDES`/`hideAt`: Ein Tipp irgendwo auf Vorhang oder leeres Bett führt genau ins Versteck (15 von 15). **Gilt für alle Missionen.**
  - Jubel 5 statt 3,8 s, Wachen schauen 5,5 statt 4,5 s auf den Tisch (weiter alle 12 s). In die Stube 27 → 40 %, sonst praktisch unverändert.
  - Lehre: Der Bot steuert Felder direkt an und merkt Tippfehler nicht – Verstecke auch mit echten Tipps (`NK.tap`) prüfen.
- **Zweiter Test (23.12.2026): auf Normal im 2. Anlauf geschafft**, Verstecke lassen sich „einfach antippen. Prima“. Schwierigkeit bleibt so.
- **Geräusche:** Schnarchen ok. Jubel klang wie „ein Knall mit Nachrauschen“ → neu aus Stimmen (`voc`: Sägezahn durch zwei Vokal-Filter, schwillt an; „Heeey!“, dann Lachen). Knarren doppelt so laut; der Besitzer hat es noch nicht bewusst gehört. Lehre: `nz` setzt sofort voll ein (Knall) – für Stimmen `voc` nehmen.
- **Bildtafel** `img/kaserne.jpg` (23.12.2026, Job 120301b7…, ein Bild), auch Vorschau nach Mission 6. „Vorschau“-Schild entfernt. Eine eigene Schlafbewegung ist nicht nötig (Soldaten liegen unter der Decke).
- Noch offen: neuen Jubel und Knarren vom Besitzer bestätigen lassen.

## Mission 8 „Die Kanäle“ (23.12.2026, vom Besitzer geschafft, mit Bildtafel)
- Konzept (unten) vom Besitzer angenommen („Ja, Rohfassung bauen“). Keine Credits verbraucht, noch keine Bildtafel.
- Karte 28×17 aus `tools/kanalkarte.py`. Zeichen: `a` Kanal, `E` = Kanalmündung (Wasser), `y` Wassertor, `o` Durchlass und `u` Rohr (nur bei Niedrigwasser), `m` Schleusenrad, `c` Zelle, `n` Uferkante.
- Code: Blöcke „Kanäle (Mission 8)“ (Aussehen) und „Kanäle: Wasser, Spuren, Schleusen, Boot, Zelle, Floß“ (`upKan`, `upBoat`, `upRide`, `kanDraw`, `kanTap`), Werte in `canal:{…}`. `KS.low`/`KS.gop` = Wasserstand/Tor. `MOV` sagt `walk()`, wer den Weg sucht (Wachen nie durchs Wasser, auf Verfolgung bei Niedrigwasser schon).
- Regeln: Still im Wasser = getaucht und unsichtbar, außer näher als etwa 2 Felder an einer brennenden Fackel. Nass 8 s, Spuren 12 s; Wachen folgen ihnen, Spur direkt ins Versteck = entdeckt. Feuer trocknet. Rad 4 s drehen (quietscht 2,4 Felder), danach sieht die Schleusenwache nach. Bootswache unerreichbar: ruft andere, zieht Ryn aus dem Wasser, wenn sie näher als 2,6 Felder schwimmt. Goldener Pfeil zeigt zum nächsten Ziel. Floßfahrt unter der Plane = sicherer Abschluss; hinausschwimmen geht auch.
- Messung Normal (blind losgelaufen, 30 Startzeiten): Hauptkanal 70 %, Steg–Feuer–Nische 47, zur Kammernische 57, Rad 47, Kanal bis Rohr 40, Durchlass 80, Becken 70, Gang 70/73/93, Zelle 100, Rad 2 93. Entspannt 70–100, Rad 45. Ganze Runde lösbar (150 s), ohne Warten 0 von 20. Tipps auf Verstecke, Räder, Zelle, Kanal 67 von 67.
- **Bildtafel** `img/kanal.jpg` (Job 9827606f…), auch Vorschau nach Mission 7. „Vorschau“-Schild entfernt.
- Lehre: Der Raum mit dem Feuer ist kein sicherer Warteplatz (die Runde schaut hinein) – daneben ist die Nische `(5,7)`.
- **Erster Test des Besitzers (23.12.2026): auf Anhieb im Ziel – im 5. Versuch geschafft**, „gut gebaut“, „die Tauchidee mag ich“. Zwei Punkte:
  - Zu nah vor Wachen getaucht = trotzdem gesehen. **Bleibt so (Besitzer: „schnell genug … war mein Fehler“):** nicht dort abtauchen, wo Wachen gerade hinschauen (Abtauchen dauert 0,3 s; ein Versuch mit 0,08 s wurde zurückgenommen).
  - Texte an der Zelle zu kurz („ein Kind dann erst recht nicht“): Hinweise bleiben jetzt **in allen Missionen** je nach Länge 4,5–15 s stehen (`toast`), Lauschen dauert 20 statt 12 s, der Schlusssatz bleibt 13 s.
  - Besitzer hatte das Öffnen des Wassertors komplett übersehen („warum war ich nun da?“), seine Tochter hatte es gesehen. Jetzt **Kamerafahrt zum Tor** nach dem zweiten Rad (`S.cine`, `cineTick`, 5,6 s, Welt hält an, Tipp überspringt), Kettengeräusch `gate`, Ziel im Einleitungstext, in der Zielanzeige und im Siegtext klar benannt. Lehre: Wichtiges, das außerhalb des Bildes passiert, immer kurz zeigen.
- `tools/kanaltest.js` = Messprogramm für die Abschnitte.
- Offen: Klang von Summen/Wasser (Besitzer hat nichts dazu gesagt), Bildtafel, evtl. Schwimmbewegung (8 Credits), Leistung am Handy.

### Konzept (angenommen am 23.12.2026)
- **Ziel:** den alten Kanal unter der Burg öffnen (Fluchtweg für den großen Coup) und die geheime Zelle aus dem Dienstplan finden. Ryn allein, Schleuder dabei.
- **Neue Idee: Wasser.**
  - *Zwei Wasserstände:* Schleusenräder stellen um. Hoch = Rinnen tief, Ryn kann schwimmen und tauchen, das Floß trägt. Niedrig = trockene Trittsteine und Durchgänge am Grund, aber keine Tauchverstecke.
  - *Tauchen:* im tiefen Wasser stillhalten = versteckt, mit Schilfrohr zum Atmen – **keine Luftanzeige, kein Zeitdruck**. Schwimmen ist langsam und leise.
  - *Nasse Spuren:* Nach dem Wasser hinterlässt Ryn einige Sekunden lang Fußspuren; Wachen, die sie sehen, folgen ihnen. An Kohlebecken trocknet sie sofort. Spuren lassen sich auch als falsche Fährte nutzen.
- **Gegner:** Bootswache mit Laterne, gleitet in festem Takt durch den Hauptkanal; zwei Fußwachen auf den Stegen; ein Ritter vor der Zelle. Niederschlagen erlaubt, Bewusstlose wachen nach 45 s auf (wie Mission 6).
- **Ablauf:** Einstieg am Fluss → 1. Hauptkanal bei Hochwasser (tauchen, wenn das Boot kommt) → 2. Schleusenkammer (Rad drehen, Wasser sinkt) → 3. trockener Grund und Trittsteine → 4. Zellengang mit Ritter → zweites Rad, Rückweg auf dem Floß als ruhige Belohnung. Vier heikle Abschnitte, jeder beginnt und endet an einem Versteck. Ziel 3–5 Versuche.
- **Geschichte:** Aus der Zelle summt eine Frauenstimme das Schlaflied, das Ryn aus ihrer Kindheit kennt. Ryn kann nicht öffnen (nur der Schlüssel des Vogts passt). Die Stimme: „Nicht heute. Erst das Diadem – er fürchtet, was es zeigt.“ Man sieht nur eine Hand am Gitter; ob es Liora ist, bleibt bis Mission 10 offen.
- **Kosten** grob bis 12 Credits (Bildtafel 1–2, evtl. Schwimmbewegung 8); Rohfassung 0.
- Lehren einplanen: Verstecke mit echten Tipps prüfen, großzügige Fenster an Stellen, an denen Tippen und Takt zusammenkommen.

## Mission 9 „Die Ablenkung“ (23.12.2026, vom Besitzer auf Normal geschafft, mit Bildtafel)
- Konzept (unten) angenommen („Ja, zu zweit bauen“). Keine Credits verbraucht, noch keine Bildtafel. Abweichungen vom Konzept: **keine Schleuder** (Bram ist der Lärm), Bram startet im Osten, Ausgang im Osten statt durchs Hoftor.
- Karte 28×18 aus `tools/ablenkungskarte.py`. Code: Blöcke „Zu zweit (Mission 9)“ (Aussehen) und „Zu zweit: Wechsel, Klopfen, Wagen, Gitter“, Werte in `duo:{…}`. `ryn` ist immer die gesteuerte Figur (`swapSt` tauscht die Inhalte, `isB` = ist Bram). Aufgaben (`duoJob`) laufen nach dem Wechsel weiter.
- Regeln: Klopfen 6,5 Felder, **nicht durch die Außenmauer (Reihe 13)**. Bewusstlose im Heu werden nie gefunden und wachen nie auf. Unterstand der Winde ist ein sicheres Versteck (wie Bett). Lässt Bram die Winde los, bevor der Haken sitzt, fällt das Gitter. Rollt der Wagen in Sicht einer Wache (< 5,9 Felder), kommt sie nachsehen. Rennen neben Pferden = Wiehern.
- Messung Normal (blind losgelaufen, 30 Startzeiten): Tor 100, Tür 90, Bram hinein 100, Hof–Stall 63, Wagen/Riegel 90–100, Winde 93, Haken 83, Heu am Turm 73, Ritter locken 97 %. Entspannt 90–100 % (20 Startzeiten). Bot-Runde mit Abwarten rund 7 min. Einzeln leichter als die Abschnitte der Missionen 6–8 → evtl. zu leicht, Test des Besitzers abwarten.
- **Bildtafel** `img/ablenkung.jpg` (Job 92ab4d73…, Ryn an der Glocke, Bram klopft hinterm Heuwagen), auch Vorschau nach Mission 8. „Vorschau“-Schild entfernt.
- Tipps auf alle Verstecke geprüft (52 Punkte). `tools/duotest.js`: `runde(t0)` spielt alles durch, `meas9()` misst die Abschnitte.
- Offen: Test durch den Besitzer (ist die Steuerung zu zweit verständlich?), Klang von Hammer/Kette/Wiehern, Bildtafel (~1 Credit), Pferde aus einfachen Formen, Leistung am Handy.

- **Erster Test des Besitzers (23.12.2026): nach dem Lockern der Stallriegel reagierte keine Figur mehr auf Tipps.** Genaue Ursache am Handy nicht bewiesen; zwei passende Fehler gefunden und behoben:
  - *Alle Missionen:* Ging ein Fingerabheben verloren, zählte jeder weitere Tipp als Zwei-Finger-Zoom (Knöpfe gingen weiter, Spielfeld tot; so nachgestellt). Jetzt räumt der erste Finger jeder neuen Berührung alte Finger weg (`ptrClear`).
  - Ryn im Heu (7,2) hinter halb geschobenem Wagen eingeschlossen, ohne Hinweis. Jetzt sagt `noWay` in Mission 9 immer, warum es keinen Weg gibt. Lehre: Ein Tipp ohne Wirkung braucht immer eine Rückmeldung.
  - `fuzz9(sec,seed)` in `tools/duotest.js` = Zufallstest auf festsitzende Figuren.

- **Zweiter Test (23.12.2026): auf Normal im 1. Versuch – „zu einfach“.** Alle Wachen außer dem Ritter geknüppelt, Bram räumte sie ins Heu; Heuwagen dadurch sinnlos. Tochter verzweifelte am Fallgitter (Text nicht gelesen, Sperrhaken hinter der Mauer nicht zu sehen). Daraufhin (2. Fassung, noch nicht getestet):
  - **Roter Sperrhebel** frei sichtbar im Glockenhof `(17.5,4.5)` mit Kette zum Gitter, statt Haken an der Mauer. Zwei Kamerafahrten (`S.cine.k` = `gate`/`hook`): Gitter oben → zeigt den Hebel; Hebel umgelegt → Bolzen rasten ein.
  - **Wer ist dran** (`duoTurn`): Zielanzeige nennt immer Figur + nächsten Schritt; ist die andere Figur dran, pulsiert der Wechselknopf („Ryn ist dran“). Lehre: Lösung nie nur im Text erklären, viele lesen ihn nicht.
  - Wachen: Stallwache ist jetzt ein **Ritter** (Heuwagen nötig: ohne ihn klappt Riegel 2 nur in 3 von 23 Startzeiten), Hofrunde hat einen **Begleiter** (Vorderen zuerst umhauen = immer Alarm, 0/30; Hinteren zuerst 13/30), dazu ein Hofposten im Osten. Torwache bleibt leicht (Einstieg).
  - Messung Normal blind: Hof–Stall 71, Hebel 58, Heu am Turm 75, Ritter locken 79, übrige 83–100 %. Entspannt 69–100 %. `ko9()` misst das Umhauen.

- **Glockenseil (23.12.2026, Wunsch des Besitzers: „weiß nicht, ob man fertig ist“):** dickes helles Läuteseil mit roten Bändern läuft per Kamerafahrt (`S.cine.k='rope'`) vom Klöppel über die Ostwand und bleibt hängen. Abhakliste `#duoc` (Pferd 1, Pferd 2, Glocke) unter dem Ziel. Der Text zur Inschrift bleibt stehen, bis Ryn hinunterklettert.

- **Heuwagen neu (23.12.2026, Besitzer: „nicht als Wagen erkennbar … wie ein eingebautes Stallteil“):** Leiterwagen längs zur Gasse, rote Speichenräder, Schiebegriffe. Stallmauer davor nur 0,45 hoch (`whAt`, Sichtlinien unverändert). Goldene Bodenpfeile in Fahrtrichtung (`CART.ar`) – vom Besitzer gelobt („super“), auch für andere schiebbare Dinge nehmen. Wagen ruckelt, wenn er dran ist; Kamerafahrt `S.cine.k='cart'`, sobald Bram zum ersten Mal im Stall steht. Tipps auf den Wagen 9/9 (vor dem Messen `S.cartSeen=true` setzen, sonst schluckt die Kamerafahrt die Tipps).

- **Dritter Test (23.12.2026): Tochter auf Entspannt durch.** Besitzer scheitert auf Normal nach dem Stall: Hofwachen standen „gefühlt nach 5 Sekunden“ wieder auf, Gitter zu gefährlich. Daraufhin (noch nicht vom Besitzer getestet):
  - *Fehler:* Sah der zweite Mann den ersten liegen, kurz bevor er selbst fiel, standen trotzdem beide nach 8 s auf. Jetzt (nur Mission 9, `rouse`) muss der Entdecker hinlaufen und 3 s rütteln; wird er selbst ausgeschaltet oder trägt Bram den Bewusstlosen weg, zählt der Fund nicht. `wake` 90 statt 45 s. Bram verstaut beide in 7–13 s. **In Mission 6 und 8 gilt noch die alte Regel (8 s).**
  - *Gitter:* Entdeckt wurde Ryn meist vom Ritter am Hebel, nicht vom neuen Hofposten (`wer9` zeigt wer/wo). Ritter schaut nur noch 2,5 statt 3,5 s zum Hebel, neues Heu `(20,9)` direkt am Gitter teilt den Weg: 83 % + 79 % blind (vorher 58 % am Stück), Hofposten schaut 4,5 von 11 s weg.
  - *Heu war nicht sicher:* Verstecke schützen nur ab 1,5 Feldern Abstand; am Heu `(13,9)` läuft die Hofrunde 1 Feld vorbei → wer geduldig wartete, wurde fast immer entdeckt. Jetzt ist Heu in Mission 9 so sicher wie der Unterstand. Lehre: Verstecke immer auch auf **langes Sitzen** prüfen (`sitz9`), nicht nur auf Antippen.
  - Testfalle: `NK.frame(zeit)` nie mit kleinerer Zeit als beim letzten Mal aufrufen – negative Zeitschritte machen alle Wachen misstrauisch.

- **Sackgasse am Gitter (23.12.2026, vom Besitzer versehentlich ausgelöst):** Er tippte den Busch am Hebel an, steuerte aber noch Bram → Bram ließ die Winde los, rannte hinein, Gitter fiel, Ryn draußen. Jetzt (`gateStop`): Solange der Hebel nicht umgelegt ist, geht Bram nicht durchs Gitter, auch nicht mit „Komm mit“; er bleibt an der Winde und sagt, dass Ryn hinein muss. Durch ein geschlossenes Gitter läuft niemand mehr hindurch. Lehre: Beim Wechseln verwechselt man leicht die Figur – ein falscher Tipp darf nie den Fortschritt zerstören.

### Konzept (angenommen am 23.12.2026)
- **Ziel:** zwei Ablenkungen für den Coup vorbereiten: (1) Seil an die große Glocke im Glockenturm, damit man sie später von draußen läuten kann; (2) in den Stallungen die Riegel der Pferdeboxen lockern. Danach beide unbemerkt hinaus.
- **Neue Idee: zu zweit.** Man steuert abwechselnd Ryn und Bram (großer runder Knopf mit dem Gesicht des anderen, Kamera schwenkt hinüber). Wer nicht gesteuert wird, bleibt stehen, wo er ist – im Versteck also sicher. Kein Zeitdruck, nichts muss gleichzeitig getippt werden.
  - *Ryn:* schleicht, passt durch Lücken, klettert am Seil, Schleuder, schlägt nieder.
  - *Bram:* langsamer und lauter, klettert nicht. Kann (a) mit dem Hammer klopfen und so eine Wache zu sich locken (beliebig oft, aber er muss danach ins Versteck), (b) schwere Dinge: Winde des Fallgitters halten, Heuwagen als Sichtschutz schieben, (c) Bewusstlose ins Heu tragen – dort findet sie niemand und sie wachen erst nach der Mission auf.
- **Zusammenspiel (vier Stellen, jede beginnt und endet für beide in einem Versteck):** 1. Hoftor: Bram klopft, Ryn huscht vorbei und öffnet ihm die Seitentür. 2. Stallungen: Bram schiebt den Heuwagen, Ryn geht dahinter in Deckung bis zu den Boxen. 3. Fallgitter zum Glockenhof: Bram hält die Winde, Ryn geht durch und legt innen den Sperrhaken ein. 4. Glockenturm: Ryn klettert, während Bram den Posten weglockt. Rückweg ruhig: Hoftor steht jetzt offen.
- **Gegner:** Torposten, Stallwache mit Laterne, Hofrunde, Ritter vor dem Glockenturm (lässt sich nur weglocken). Pferde werden unruhig (Wiehern = Geräusch), wenn jemand neben ihnen rennt. Wird einer der beiden gefasst, ist die Mission verloren.
- **Geschichte:** In der Glocke ist eine Inschrift: „Gestiftet von Liora, Herrin dieser Burg“. Die Burg gehörte also einmal ihr, nicht dem Vogt. Ryn sagt nur: „Das Lied … ich kenne es von meiner Mutter.“ Ob Liora ihre Mutter ist und in der Zelle sitzt, bleibt bis Mission 10 offen. Bram gesteht, dass er vor Jahren ein Schloss für eine Tür schmieden musste, die er nie sehen durfte.
- **Vorteil für Mission 10:** Wechseln zwischen Ryn und Bram, Glocke und Pferde werden dort die Werkzeuge des großen Coups.
- **Anfänger mitnehmen:** erste Stelle erklärt nur den Wechsel; goldener Pfeil zeigt für die gesteuerte Figur; Kamerafahrt, wenn eine Handlung anderswo etwas auslöst (Lehre aus Mission 8); lange Hinweistexte.
- **Technik:** Bram hat schon Modell, Gehen, Rennen, Stehen; Wachen sehen und fassen ihn bereits (`targets()`). Neu: Steuerung für zwei Figuren, Heuwagen, Klopfen, Tragen, Pferde. Größtes Risiko: Steuerung zu verwirrend → Rohfassung zuerst mit Stelle 1 und 2 selbst prüfen.
- **Schwierigkeit:** Ziel 4–6 Versuche. Größe etwa wie Mission 8.
- **Kosten:** Rohfassung 0 (Pferde aus einfachen Formen). Später Bildtafel etwa 1 Credit; echtes Pferde-Modell etwa 30 Credits, nur nach Rückfrage.
- **Einfachere Alternative:** Ryn allein, Bram klopft auf Knopfdruck von einem festen Platz aus. Weniger Neues, dafür leichter zu lernen.

## Mission 10 „Die Schatzkammer“ (23.12.2026, vom Besitzer abgenommen, mit Bildtafeln)
- Konzept (unten) angenommen („Ja, so bauen“), **mit Zwischenständen** nach Kapitel 1 und 2. Keine Credits verbraucht. Liora ist vorläufig `dame.glb`, silberweiß umgefärbt.
- Aufbau: `chapters:[…4…]` in der Mission; ein Kapitel je Seitenaufruf (`?m=10&k=1..4`, 4 = Finale im Burghof von Mission 1). Zwischenstand `CPS` in localStorage `nk-cp10`; „Von vorn beginnen“ auf der Startkarte. Karten aus `tools/coupkarte.py`.
- Code: Blöcke „Der Coup (Mission 10): Aussehen“ und „… Ablauf“, Werte in `coup:{…}` (`CP`). Laufwege = Punkte am Boden (gold = Glocke lockt sie, blau = Pferde). Türen in Kapitel 2 sind nur zu, nicht verschlossen, und offene Türen stören niemanden.
- Kapitel 3: Ryn Schlüssel, Bram Meisterschloss (5 Stifte), Bram dreht mit der Kurbel drei Lichtwände der Reihe nach weg, Ryn huscht zwischen grün umrandeten Schatten. Beide halten vor einer Lichtwand von selbst an. Kamerafahrten: Tresor, Diadem, Zelle, Finale (Tipp springt zum nächsten Satz).
- Messung Normal blind (20 Startzeiten): Kap. 1 25–90 % (hart: Nische 17 → Ostraum 25), Kap. 2 27–100 %, mit Glocke/Pferden meist 60–100; Kap. 3 Vorzimmer 60–100, Mondlicht 88–92, Diadem 54. Ritter an der Zelle: Klopfen direkt neben der Nische (17,17) 100 %, weiter weg 6–44. Kap. 2 ist mit jeder Reihenfolge der Ablenkungen und auch ohne durchspielbar.
- `tools/couptest.js`: `mess`, `wer`, `sitz`, `start`, `runde` (Kap. 1), `runde2(lure,l2)`, `runde3`, `mond`, `ritter`, `fuzz`. Testfalle: Vor Tests ohne Wartezeit ist `S.spotted` aus dem Zwischenstand vorbelegt.
- Lehre: Auch der **Startplatz** muss langes Stehen aushalten (Text lesen) – in Kapitel 2 und 3 lief anfangs eine Wache vorbei.
- Offen: Test des Besitzers, Leistung am Handy, echtes Modell für Liora (~35–40 Credits), Bildtafeln (~2–3), Klang der Glocke.

- **Erster Test des Besitzers (23.12.2026):** Kapitel 1 auf Normal im 2. Anlauf („nicht wirklich spannend. Aber ok“). Tochter auf Entspannt ganz durch. Drei Fehler, behoben (noch nicht vom Besitzer bestätigt):
  - *Kapitel 2 leer:* beide Ablenkungen sofort gedrückt → alle Wachen weg, kamen nie zurück (Rückkehr nur, wenn beide im Versteck). Jetzt **nie beide zugleich** (Knopf gesperrt mit Erklärung), Rückkehr spätestens im übernächsten Raum. `bummel()` = Probe ohne Verstecken: 0 von 20 kommen durch. Lehre: Auch den faulsten Weg testen, nicht nur den vorgesehenen.
  - *Meisterschloss:* ab dem vorletzten Stift Seite vergrößert, Flackern, nichts ging mehr. Vermutlich Doppeltipp-Zoom des iPhones beim schnellen Tippen (hier nicht nachstellbar); der eigene Gestenschutz sperrte das Zurückzoomen. Jetzt `touchend` abgefangen (alle Missionen), Zoom stellt sich selbst zurück. Roter Warnrand = `#lkr` mit Deckkraft statt neu gezeichnetem Schatten.
  - *Diadem:* Ryn lief neben den Sockel. Jetzt zählt jeder Tipp rund um den Sockel, und steht sie davor, greift sie von selbst zu; Tausch 1,8 statt 2,4 s.
- **Zweiter Test (23.12.2026): „nun passt technisch alles“** – Schloss-Flackern weg. Kapitel 3 etwa 7–8 Versuche, Kapitel 2 „machbar und nicht mehr so einfach“. **Schwierigkeit bleibt so**, auch Kapitel 1. Lioras Figur (umgefärbte Dame, blaues Kleid, braunes Haar) **bleibt**, kein eigenes Modell nötig.
  - Leuchten des Diadems war „wie Glühwürmchen im Nebel“ → `rays()`: goldener Strahlenkranz (zwei Sterne) und Lichtkegel nach oben. Sockel, Ryns Hand, Finale.
  - Knopf nach Kapitel 3 heißt „Weiter zum Finale“ (Tochter dachte bei „Weiter: Der Burghof“, es geht zurück zu Mission 1).
  - **Bildtafeln** `img/coup1c.jpg`, `coup2.jpg`, `coup3.jpg`, `coup4b.jpg` (Jobs e8c15375, 8fb8a782, 0fb14cae, e089012f; je 0,75 Credits; Kapitel 1 am selben Abend ersetzt durch 234d3df0: Bram schien Ryn mit dem Hammer zu schlagen und hatte zwei Hämmer → Bilder immer auf doppelte Gegenstände und missverständliche Posen prüfen), je Kapitel eine, auch als Vorschau auf der Karte davor. „Vorschau“-Schild entfernt: **Akt 2 ist damit vollständig.**
  - Bilder nachgebessert (Besitzer): Liora war „so kantig“ (Job 77fce385: feiner Stoff, um die 50, graue Strähnen, Elfenohren wie Ryn). Lose Kette bei Bram entfernt (Job 8458dae1). Lehren: „low-poly“ im Prompt macht Figuren ohne eigene Vorlage kantig; Kleinigkeiten **nicht von Hand retuschieren**, sondern mit nano_banana_3 (`use_case:edit`, „change nothing else“) entfernen lassen.
  - Pferde aus einfachen Formen: Besitzer findet sie „nicht so schlimm“; echtes Modell (~30 Credits) vorerst nicht.
- **Handy wird warm (Besitzer, 23.12.2026):** Mission 10 zeichnet nicht mehr als andere. Alle Missionen: Pixeldichte am Handy höchstens 1,7 statt 2, Schatten jedes zweite Bild, hinter Karten/Schloss nur 15 Bilder/s. Nächste Stufe falls nötig: 30 Bilder/s als Schalter „Akku sparen“.

### Konzept (angenommen am 23.12.2026)
Wunsch: „Da müssen wir noch mal alles geben... Finaaaale!“
- **Ziel:** das Sternendiadem holen, Liora befreien, zu dritt mit dem Boot hinaus. Ryn und Bram, Wechselknopf wie Mission 9.
- **Drei Kapitel** mit **Zwischenstand nach Kapitel 1 und 2** (vom Besitzer so bestätigt; in Mission 6 hatte er einen abgelehnt). Zwischenstand auch nach dem Schließen des Browsers erhalten.
  1. *Der Weg hinein:* durch das offene Wassertor (Mission 8, eine Tauchstelle) in den Keller. Eine kurze Schwimmstelle, dann Kellertreppe. Dienstplan (Mission 7): Ryn kennt die Runden → Laufwege der Wachen sind als feine Linien am Boden zu sehen.
  2. *Die Ablenkungen:* Halle, Gang und Vorraum sind stark bewacht. Zwei Knöpfe, je einmal: **Glocke** (Wachen in Halle und Gang laufen zum Turm) und **Pferde** (Wachen am Hof und Vorraum laufen hinaus). Der Spieler wählt, wann und welche zuerst. Wer weg ist, bleibt weg, bis Ryn und Bram im nächsten Versteck sind – kein Zeitdruck. Ohne Ablenkung geht es auch, nur kniffliger → keine Sackgasse, mehrere Lösungen.
  3. *Die Schatzkammer:* zwei Schlösser (Ryn: nachgemachter Schlüssel aus Mission 6; Bram: sein Meisterschloss, Stift-Minispiel mit 5 Stiften, eingerastete Stifte bleiben). Drinnen **neues Element Mondspiegel**: Lichtstrahlen aus Dachluken wandern über Silberspiegel in festem Takt durch den Raum; wer hineintritt, löst das Läutwerk aus. Bram dreht außen an der Kurbel einzelne Spiegel weg, Ryn huscht von Säule zu Säule. Am Sockel: Diadem gegen gleich schweres Gewicht (von Bram geschmiedet) tauschen.
- **Wendung:** Das Diadem leuchtet nur bei Lioras Familie – und in Ryns Hand leuchtet es. Das ist, was der Vogt fürchtet: Es zeigt, wem die Burg gehört. Der Schlüssel des Vogts passt auch in die Zelle (Schloss von Bram, siehe Mission 9). Liora ist Ryns Mutter.
- **Finale ohne Kampf:** Im Burghof (Ort von Mission 1) stellt der Vogt die drei mit allen Rittern. Er ruft „Ergreift sie!“ – Liora setzt das Diadem auf, es strahlt, und die Ritter, die man das ganze Spiel über nie besiegen konnte, knien einer nach dem anderen nieder. Der Vogt steht allein. Kurze Kamerafahrt, danach Abspann Akt 2. (Statt Bootsflucht; das Boot bleibt der geplante Weg, der versperrt ist.)
- **Gegner:** 2 Hallenwachen, Gangposten, Ritter auf Runde, Vorraumwache mit Laterne, Ritter vor der Zelle. Bewusstlose: Regeln wie Mission 9 (90 s, `rouse`).
- **Schwierigkeit:** 5–8 Versuche auf Normal; jedes Kapitel 3–4 heikle Abschnitte, jeder beginnt und endet an einem sicheren Versteck. Kein Zeitdruck.
- **Lehren einplanen:** Lösung nie nur im Text (Kamerafahrt, goldene Pfeile, „wer ist dran“), Verstecke auf langes Sitzen prüfen, falscher Tipp zerstört nie Fortschritt, Ziele nicht hinter hohe Dinge stellen.
- **Kosten:** Rohfassung 0 Credits (Liora vorerst aus einfachen Formen). Später 3D-Modell Liora etwa 35–40, Bildtafeln (Start, Schluss) etwa 2–3; nur nach Rückfrage. Stand zuletzt etwa 308.

## Veröffentlichung (Plan des Besitzers, 23.12.2026)
- Erst Akt 2 fertig, dann **zuerst nur Google Play**, evtl. etwas Werbung; Apple (99 $/Jahr) erst, wenn es dort läuft.
- Google Play: 25 $ einmalig; neues privates Konto braucht einen geschlossenen Test mit mind. 12 angemeldeten Testern über 14 Tage am Stück und Zugriff auf ein Android-Gerät. Besitzer spielt auf einem iPhone 16 Pro → **auf einem einfachen Android-Handy testen**, bevor veröffentlicht wird (Festsaal lief auf dem iPhone flüssig).

## Hände der Wachen (18.12.2026)
- Besitzer: Hand der Wachen „wie eine Gummihand ab Handgelenk, hängt immer nach unten“. Das Meshy-Skelett hat 24 Knochen, **keine Fingerknochen** – die Hand ist ein Block am Handgelenk (`RightHand`/`LeftHand`), die Clips knicken ihn schlaff ab. Lösung ohne Credits: `wristFix` setzt das Handgelenk jedes Bild in die Grundstellung (gerade Verlängerung des Unterarms), rechts ganz, links zu 75 % (nicht bei Laternenwachen).
- **Fäuste (18.12.2026, auf Wunsch des Besitzers):** In Blender untersucht – die Hand ist ein Klumpen mit Fingerstummeln (211 Punkte), Fingerknochen hätten nichts gebracht. Stattdessen: `tools/faust.py` baut in Blender eine Low-Poly-Faust → `models/faust.glb` (84 KB; Handlänge 1, Handgelenk y=0, Finger +y, Daumen −x, Handfläche −z). Im Spiel (`addFists`/`fistFrame`): Punkte der Klumpenhand werden aufs Handgelenk zusammengezogen (unsichtbar), die Faust hängt am Handknochen, Ausrichtung aus den Handpunkten berechnet (Länge, Breitenachse, Daumenseite), Größe 0,9 × Handlänge. Hautfarbe 0xc98a6e, beim Ritter Rüstungsfarbe. Speer sitzt mitten in der rechten Faust (`handOff`). Gilt für alle Wachen (geteilte Geometrie, nur einmal umgebaut).
- **Blender** liegt portabel in `M:\Claude\blender\blender-5.3.1-windows-x64\blender.exe` (C: ist fast voll). Aufruf ohne Fenster: `blender.exe --background --python skript.py -- argumente`. Higgsfield hat auch Blender („3D Jutsu“, kostenlos, aber nur Katalog-Modelle, keine eigenen Dateien; „Blender Studio“ auf Miet-GPU ab 71 Credits/h).

## Holzkisten (18.12.2026, Wunsch des Besitzers: detailreicher, mit Holztextur)
- `crate()` baut jetzt eine Kiste mit Brettern (Holztextur selbst gezeichnet per Canvas in `woodTex`: Maserung, Astlöcher, Fugen, Kantenschatten), dunklem Rahmen an allen 12 Kanten, Querstrebe auf jeder Seite und dem Deckel, Nagelköpfen. Alles in einer gemeinsamen Form (`crateGeo`, 2 Materialgruppen) → wenig Zeichenaufwand. Drei Holzvarianten, Auswahl nach Position. Kostet keine Credits.

- Bergfried-Tür in Mission 1 (`archDoor`, 18.12.2026, Wunsch des Besitzers): Rundbogentür als ein Stück, senkrechte Bretter mit Maserung (`doorTex`, Canvas), dunkler als vorher, Eisenbänder mit Nägeln, Ring. Vom Besitzer gelobt („sieht doch gut aus“).

- **Sandwege (18.12.2026):** Besitzer: Waldweg „sieht aus wie Karton zerrupft und hingeschmissen“. Erdfelder (p, E, F und Erde unter Dorf-Objekten) zeichnen jetzt keine gedrehten Quadrate mehr, sondern `sandPath()` malt eine durchgehende Fläche: je Feld versetzte Kreise, Nachbarn mit geschwungenen Linien verbunden, weicher Rand in drei Durchgängen, ausgefranst, Sand mit Körnung, Kieseln und Flecken (Canvas 32 px je Feld, ein Bild über die ganze Karte, nimmt Schatten an). Gilt für Wald und Dorf (Mission 2, 3).
- Strohplatten im Käfig (Mission 1) entfernt – sahen aus wie Kartons.

## Optik nach der Konzeptskizze (18.12.2026, Wünsche des Besitzers)
- **Mauern:** `tex/mauer.jpg` (Higgsfield nano_banana_3, Job c2b4eaad…, 0,75 Credits, 1024 px) – gemalte blaugraue Steinblöcke. `wallTile` sammelt Quader in `WQ`, daraus eine Form mit Texturkoordinaten aus der Weltlage (×0,34), verdeckte Seiten fallen weg; Abdeckplatte etwas heller. Die alten Einzel-Ziegel (BR) sind weg.
- **Zinnen** (nach Fotos des Besitzers, 18.12.2026): an jeder Außenkante eine schmale Brüstung, darauf Steinblöcke – **Block und Lücke gleich breit (½ Feld)**; innen bleibt ein begehbarer Wehrgang bzw. freies Turmdach. Dünne Mauern (1 Feld) nur auf der Außenseite (Seite zum näheren Kartenrand). Ab Höhe 3 (Bergfried, Turm) steht die Brüstung weiter über, darunter Kragsteine. Niedrige Außenmauern `l` flacher. Alles als Quader in `WQ` mit Mauertextur (die alten gerundeten `MERL`-Blöcke werden nicht mehr erzeugt). Vom Besitzer: „Ja, super“.
- **Fässer** (`barrel`): gewölbtes Drehprofil, 14 Dauben mit Maserung (Canvas), vier Eisenreifen, Deckel aus Brettern mit Rand. **Tische/Schreibtisch** mit Holzmaserung (`woodMat`), Tisch mit Beinen nur an den Außenecken.
- **Fackeln** (`torchHead`, Steh- und Wandfackeln): eiserner Korb mit Rand und Streben, Pechwickel, Flamme als Tropfenform in drei Schichten (additiv, leuchtender Kern). Spielwerte unverändert.
- **Büsche und Hecken:** gemalte Blatt-Textur (`leafTex`) auf runden Ballen (Ikosaeder Stufe 2), Farbe je Ballen bleibt.
- **Fenster und Fahnen (18.12.2026, Besitzer: Fenster sahen aus wie „helle iPads“):** Bergfried-Fenster = `archWin()`: Rundbogen aus hellen Steinen mit Fugen, Sims, warm leuchtendes Bleiglas mit Rautengitter (`winTex`, Canvas), leichter Schein auf der Wand. Fahnen = `banner()`: gewellter Stoff, unten spitz, blau mit Goldrand und eigenem Wappen des Vogts (goldener Turm mit Stern – bewusst keine Lilie o. Ä. aus fremden Vorlagen), Stange mit Goldknäufen, Quaste. Hausfenster im Dorf: Textur mit Holzrahmen und Kreuz (`winMat`), bleibt auch klein erkennbar.
- **Wald (18.12.2026, Besitzer: Tannen brauchen Struktur):** Tannen aus drei Stufen (`tierGeo`: Kegel mit gezacktem, hängendem Unterrand), gemalte Nadel-Textur (`needleTex`); runde Laubbaumkronen mit der Blatt-Textur der Büsche. Material über `seeMat(c,em,map,smooth)`, `inst(...,m)`.
- **Lagerfeuer** (`campfire`, Wunsch des Besitzers): Ring aus flachen dunklen Steinen, Asche mit Glut, fünf Holzscheite als Zelt mit glühenden Enden, Flammen wie bei den Fackeln (`thInit`/`TH`), nur größer und mit mehreren Zungen; `f1`/`f2` sind Gruppen fürs Flackern. Spielwerte unverändert.
- **Dorfhäuser** (Mission 3 und 4): Dachziegel-Textur (`roofTex`, Reihen versetzter Biberschwanz-Ziegel, etwas Moos; UV je Haus nach Dachgröße), Haustür mit Brettern, Eisenbändern und Ring (`houseDoorTex`).

## Hauptmenü und Abspann Akt 1 (18.12.2026, Wunsch des Besitzers)
- **Hauptmenü** (`#titlem`): erscheint bei Aufruf **ohne `?m=`** (also über den normalen Link). Titelbild `img/titel.jpg` (Higgsfield nano_banana_3, Job ada1bef1…, Ryn auf der Zinne über dem Burghof; 1600 px, Ausschnitt 24 % von links, damit Ryn im Hochformat zu sehen ist). Knöpfe: Spiel beginnen/Weiterspielen (→ erste noch nicht geschaffte Mission), Missionen, Ton/Musik, Schwierigkeit, „Ende von Akt 1“ (erst wenn geschafft), Mitwirkende. „Hauptmenü“-Knopf auch in Pause- und Endkarte (`data-home`).
- **Akt-Ende:** Mission mit `actEnd:1` (Mission 5) → auf der Siegkarte „Ende von Akt 1“ → Tafel `#actm` mit `img/akt1.jpg` (Job f4e042df…, Ryn und Bram über dem Grundriss in der Schmiede), Geschichte (zwei Schlösser an der Schatzkammer, Schlüssel des Vogts, Burgfest in drei Tagen, Andeutung zum Diadem) und Ausblick „Akt 2 · Der Coup – kommt bald“.
- **Abspann** (`#roll`, `CREDITS`, `openRoll`): Namen laufen 46 s nach oben, „Schneller“ = 4-fach, am Ende „Danke fürs Spielen!“. Name des Besitzers in `CREDIT_NAME`: **„Messmann“** (Wunsch des Besitzers, 18.12.2026 – nicht „androidmessmann“; das ist nur noch der GitHub-Kontoname in der Adresse). Testspieler oder andere Namen Dritter nur mit Zustimmung nennen.
- Kosten: 2 Bilder à 0,75 Credits.

## Kamera (18.12.2026)
- Besitzer und Tochter: Beim Verschieben der Karte (Laufwege beobachten, mit der Schleuder zielen) sprang sie nach ~2 s zurück auf Ryn – sehr nervig. Jetzt bleibt die Karte nach Verschieben/Zoomen stehen, bis Ryn gut 1,5 Felder weitergelaufen ist (`manual` = Ryns Position beim Verschieben), am Seil (nicht oben) oder bei Missionsende.

## Ton (18.12.2026)
- Alle Geräusche werden im Browser erzeugt (Web Audio, keine Dateien, kostet nichts): Abschnitt „Ton“ in `index.html` (`SFX`, `sfx(name,x,z,lautstärke)`). Mit Ort: leiser mit Abstand zu Ryn, links/rechts verteilt. Ton startet erst nach dem ersten Tippen (Browserregel).
- Geräusche: Ryns Schritte (Gras leise, Pflaster lauter, Rennen laut), Schritte der Wachen mit Klirren (man hört sie kommen), „Hm?“ bei Verdacht, Alarm, Horn, Fackel zischt aus, Schleuder-Wusch, Stein klackert, Tonkugel platscht, dumpfer Schlag beim Ausschalten, Truhe/Käfigtür knarren, Glöckchen beim Fund, Enterhaken, Seil, Sieg/Niederlage. Fackelknistern in der Nähe, im Wald/Dorf leise Grillen und manchmal eine Eule. **Kein Wind-Rauschen** (Besitzer, 18.12.2026: „klingt wie ein Mikro im Wind. Schlimm“ – entfernt, `ambStart` wird nicht mehr aufgerufen). Grillen seltener und leiser gemacht.
- Schalter „Ton: an/aus“ auf der Startkarte und im Pausemenü (localStorage `nk-snd`). Im Menü/Pause ist der Ton angehalten.
- **Handy-Test (18.12.2026):** Am PC Ton ok, Lautstärke angenehm. Auf dem Handy des Besitzers und dem iPhone 11 der Tochter kein Ton; am iPhone nach dem Erwischtwerden ruckeliges Kartenverschieben. Änderungen:
  - Ton wird jetzt beim Fingerabheben/Klick freigeschaltet (`pointerup`/`touchend`/`click` – `pointerdown` mit dem Finger zählt für Browser nicht als Berührung, die Ton erlaubt), dazu der stumme Mini-Ton für das iPhone; bei jedem Tipp wird ein angehaltener Ton neu gestartet.
  - Pause/Menüs drehen den Ton nur leise (`sndVol`), statt ihn anzuhalten (am Handy ließ er sich ohne Berührung nicht wieder starten, und das ständige Neustarten pro Bild kostete Zeit).
  - Spielfeldgröße nur noch höchstens 4×/s nachführen (`RSAT`); Seite fest (`html,body{position:fixed}`), Zwei-Finger-Zoom der Seite gesperrt (`gesturestart`, `.modal{touch-action:pan-y}`) – vermutlich wurde auf der Endkarte die Seite gezoomt, und danach kämpfte das Zurückscrollen in jedem Bild gegen das Verschieben.
  - iPhone: **Lautlos-Schalter muss aus sein**, sonst ist Browser-Ton stumm.
  - **iPhone 11 der Tochter wieder stumm (23.12.2026, beim Besitzer ging er; laut Besitzer vermutlich das Gerät selbst, auch Videos sind dort kaum zu hören – nicht weiter suchen):** `navigator.audioSession.type='playback'` (Ton auch bei Lautlos-Schalter, ab iOS 16.4; andere Musik-Apps werden dabei evtl. angehalten); hängt der Ton (`acCheck`: läuft nicht oder Ton-Uhr steht 0,7 s nach einer Berührung), baut die nächste Berührung ihn neu auf. „Ton: an“ spielt einen Probeton, auch im Menü. Am iPhone noch nicht bestätigt.
  - **Vom Besitzer bestätigt (18.12.2026):** Ton geht jetzt am Handy, kein Ruckeln mehr.
- Musik, 1. Versuch: Higgsfield/ElevenLabs Music v2.5 (90 s, 13 Credits, Job 39bfbf13…) – **vom Besitzer abgelehnt: „viel zu eintönig und nervt schon nach 2 Minuten“**, Datei gelöscht. Lehre: kein kurzes Stück in Dauerschleife.
- Musik jetzt: `ton/musik_exploration.mp3` = „Medieval: Exploration“ von RandomMind (https://opengameart.org/content/medieval-exploration, **CC0**, keine Namensnennung nötig – im Abspann trotzdem nett), ca. 3:50, mit ffmpeg auf 96 kbit/s verkleinert (2,8 MB). Vom Besitzer ausgewählt (18.12.2026), **nur leise** (`MUS.vol` 0,14), damit die Geräusche hörbar bleiben. Geladen erst nach dem ersten Tippen, Schleife mit 4 s Überblendung (`musTick`), Schalter „Musik: an/aus“ (localStorage `nk-mus`), `MUSIC` schaltet sie ganz ab.
- Weitere freie Kandidaten (Lizenz geprüft, OpenGameArt): The Bard's Tale / The Old Tower Inn (RandomMind, CC0, eher Taverne – fürs Menü/Siegkarte), Soft Mysterious Harp Loop (VWolfdog, CC-BY 3.0), Covert Mission (Magnesus = „Tomasz Kucza / magory.games“, CC-BY 4.0), Stealth steady basic (SouljahdeShiva, CC-BY 3.0). CC-BY = Namensnennung im Spiel nötig; NC-Lizenzen gehen nicht (Verkauf).

## Kampagne und Geschichte (vom Besitzer übernommen am 17.12.2026)
Grundgeschichte: Bram ist der Schmied, der Schlösser und Schlüssel der Burg geschmiedet hat. Der Vogt hat ihn eingesperrt, weil Bram dessen Geheimnisse kennt. Ryn befreit ihn, weil sie dieses Wissen braucht – ihr eigentlicher Grund zeigt sich nach und nach. Je Mission eine neue Spielidee; Schwierigkeit langsam steigern.
1. **Der Burghof** (fertig): Bram befreien. Ohne Schleuder.
2. **Der Nachtwald:** Bram durch den Wald nach Hause in sein Dorf bringen; Suchtrupps des Vogts. Neu: **Wachen mit Laternen** (wanderndes Licht verlängert ihren eigenen Kegel), Mondlichtungen, dunkles Unterholz, hohes Gras. Nur leicht schwerer.
3. **Die Schmiede:** Dorf von Soldaten besetzt. Ryn bekommt die **Schleuder** von Bram (zum Dank geschmiedet bzw. in einer Kiste in seiner alten Werkstatt). Ab hier 3 Steine / 3 Wasser-Tonkugeln; Mission nur mit Schleuder lösbar.
4. **Der Turm:** Grundriss der Burg oben im Wachturm (Schatzkammer und alter Kanal eingezeichnet); Fackeln an der Turmwand löschen, im Dunkeln am Seil hochklettern.
5. **Zurück in die Burg:** Einbruch ins Innere, Schreibstube des Vogts; Dietrich + Schloss-Minispiel, Ritter. Wendung: Die Schatzkammer hat ein zweites Schloss – der Schlüssel des Vogts.

**Kampagnenbogen „Der Coup“ (vom Besitzer abgenommen, 17.12.2026):** Ziel ist das **Sternendiadem** in der Schatzkammer der Burg, hinter Brams Meisterschloss (evtl. gehörte es einst Ryns Mutter – nach und nach enthüllen). Jede Mission bringt ein Teil für den großen Einbruch, wie im Einbruchsfilm. Der Besitzer liebt Einbruchsfilme.
- Akt 1 „Die Flucht“: Missionen 1–5 wie oben.
- Akt 2 „Der Coup“ (Reihenfolge/Inhalt noch änderbar): 6 Das Burgfest – Wachsabdruck vom Schlüssel des Vogts unter den Gästen (Bram schmiedet die Kopie); 7 Die Kaserne – Dienstplan der Wachen; 8 Die Kanäle – Weg unter die Burg öffnen; 9 Ablenkung vorbereiten (Glockenturm oder Stallungen); 10 **Die Schatzkammer** – großer Coup mit allem.
- Kaufmodell-Vorschlag: Mission 1–2 gratis, Kampagne ab Mission 3 (Schleuder als Anreiz).
- **Umfang (Entscheidung des Besitzers, 17.12.2026): mindestens 10 Missionen** für die Kaufversion – zwei Akte à 5. Akt 1 „Flucht“ = Missionen 1–5 oben; Akt 2 „Das Geheimnis des Vogts“ (Ryns eigentlicher Grund) noch zu planen. Ziel ca. 3,99 €, 2–4 Stunden Spielzeit. Weg: Akt 1 + Feinschliff (Ton, Musik, Hauptmenü, Kauf-Freischaltung) erst im Browser testen lassen, dann Akt 2, dann Stores. Mehr Wiederspielwert über Stilwertung, Nebenziele/Abzeichen und Schwierigkeitsstufen.
- Zwischen den Missionen kurze Texttafeln mit je einem Bild (Higgsfield, Stil der Konzeptbilder).
- Eigene Namen und Geschichte; nichts aus Thief o. Ä. übernehmen.

## Missionsideen des Besitzers
- **Turm erklettern (16.12.2026):** Ryn klettert an einem Seil/Enterhaken eine Turmwand hoch, um oben z. B. eine Karte zu holen. Beim Klettern kann sie sich weder verstecken noch fliehen → erst alle Fackeln an der Turmwand mit Wasserbeuteln (Schleuder) löschen, dann im Dunkeln hoch. Evtl. Wache auf dem Wehrgang mit erkennbarem Blickrhythmus über die Brüstung. Kletter-Animationen gibt es bei Meshy (Kategorie Climbing). Setzt Lichtmechanik + Wasserbeutel voraus.

- **Dietrich und Ritter (17.12.2026):** Ryn bekommt später einen Dietrich; bestimmte Türen aufzubekommen dauert eine Weile (Fortschrittsring an der Tür, Ryn kniet und ist dabei nicht versteckt). Daran vorbei patrouilliert ein **Ritter in Rüstung, der nicht bewusstlos zu schlagen ist** – wer es versucht, wird immer erwischt. Ergänzungen von Claude (noch nicht abgestimmt):
  - Dietrich passt zur Geschichte: Bram hat die Schlösser der Burg geschmiedet → sein Wissen/Werkzeug ist genau das, was Ryn braucht. Naheliegend für Mission 5 „Zurück in die Burg“.
  - Fortschritt am Schloss bleibt beim Unterbrechen erhalten (kein Zeitdruck, nur Rhythmus: Knacken in den Lücken der Ritter-Runde).
  - Ritter fair machen: Rüstung klirrt (Geräuschring, man hört ihn kommen), geht langsamer, Visier = schmalerer Sichtkegel; vor dem ersten Versuch ein Hinweis, dass Knüppeln bei ihm nicht geht (z. B. Schild-Symbol über dem Kopf).
  - Ablenkung per Stein funktioniert beim Ritter weiter.
- **Entscheidung des Besitzers (18.12.2026): Bewusstlose Wachen wachen erst ab Akt 2 (Mission 6) wieder auf** und schlagen dann Alarm. In der Einleitung von Mission 6 erklären. Anlass: In Mission 4 war es leicht, sobald alle Wachen schliefen (außer der unerreichbaren Gerüstwache).
- **Mission 5 = Einbruch ins Innere der Burg (vom Besitzer gewünscht, 17.12.2026, „Ich liebe Einbruchsfilme“):** Gänge, Säle, Kammern, Wandfackeln, Teppich (leise) vs. Stein (laut), verschlossene Türen (Schreibstube/Archiv des Vogts), Ritter auf Runde. Innenwände zwischen Ryn und Kamera durchsichtig (wie Bäume/Häuser).
- **Schloss-Minispiel (Idee des Besitzers, 17.12.2026):** Beim Knacken öffnet sich ein Minispiel über dem Bildschirm – man sieht die Umgebung nicht, während der Ritter näher kommt. Vorbild war ein bekanntes Zauberer-Spiel; **nicht dessen Minispiel nachbauen**, eigene Umsetzung. Vorschlag Claude (noch nicht abgestimmt):
  - Brams Schloss mit 3–5 Stiften; jeder Stift wippt auf und ab, Tippen genau dann, wenn er an der goldenen Linie steht → Stift rastet ein. Daneben getippt: Stift fällt zurück und es klackt leise (kleines Geräusch). Schwerere Schlösser = mehr Stifte, schnelleres Wippen.
  - Fortschritt (eingerastete Stifte) bleibt beim Abbrechen erhalten; Abbrechen jederzeit („Zurückziehen“). Kein Countdown – die Spannung kommt nur vom Ritter-Rhythmus, den man vorher beobachtet.
  - Warnung ohne Sicht: Klirren der Rüstung wird lauter, **und** sichtbar (Bildschirmrand pulsiert, Schritt-Symbol), weil viele am Handy ohne Ton spielen.
  - Setzt Ton voraus → Ton/Geräusche vor Mission 5 einbauen.

## Nächste Schritte (Vorschlag)
1. Auf dem Handy testen (Leistung, Steuerung, Lesbarkeit).
2. Ausschalten verteuern: Bewusstlose wachen auf oder müssen versteckt werden; Bewusstlose tragen.
3. Figuren aufwerten (echte 3D-Modelle, z. B. Higgsfield 3D + Mixamo-Animationen).
4. Mission 2 mit neuen Elementen (z. B. Hunde, Schlüssel).
5. Idee des Besitzers (erinnert ihn an Thief): Fackeln aus der Ferne löschen. Eigene Umsetzung: **Wasserbeutel für Ryns Schleuder** (begrenzte Anzahl, wie die Steine). Keine Namen oder Begriffe aus Thief übernehmen.
6. Vom Besitzer begrüßt: **Bodengeräusche** (Stein laut, Gras/Teppich leise) und eine **Sichtbarkeitsanzeige** im HUD, die zeigt, wie gut Ryn gerade zu sehen ist (Licht, Schatten, Busch).
7. Figuren als echte 3D-Modelle (Vorbild: ein Browserspiel eines YouTubers, gebaut mit Claude + Higgsfield; dort glTF mit Skelett und Clips idle/walk/attack/death, ca. 1 MB je Figur, GLTFLoader + SkeletonUtils). Weg über Higgsfield/Meshy: Konzeptbild in A-Pose → `image_to_3d` mit Textur + Rigging (35 Credits, mit einer Animation 38) → weitere Clips per `3d_rigging` (8 Credits je Clip). Nützliche Clips: Sneaky_Walk (559), Idle (0), RunFast (16).

## Arbeitsweise
Commits mit kurzer deutscher Beschreibung direkt auf `main` pushen. GitHub Pages aktualisiert sich dann in 1–2 Minuten.
