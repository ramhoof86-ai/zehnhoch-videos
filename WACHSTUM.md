# Zehnhoch: Wachstums- und Monetarisierungsplan (Stand 2026-12-09)

## Ziel und Lage
- Ziel: YouTube Partner Program (YPP). Quelle (offizielle Hilfeseite, gelesen 2026-12-09): https://support.google.com/youtube/answer/72851
  - Weg 1: 1.000 Abonnenten + 4.000 öffentliche Sehstunden in 12 Monaten. Shorts-Feed-Stunden zählen dafür NICHT.
  - Weg 2: 1.000 Abonnenten + 10 Mio. Shorts-Aufrufe in 90 Tagen.
  - Ab 2027-02-01 neue YPP-Bedingungen (Details: https://support.google.com/youtube/answer/12843009, nicht gelesen).
- Stand 2026-12-09 (Studio): Folge 1 2.144, Folge 2 1.140, Folge 3 468 Aufrufe; 1 Abonnent aus Folge 1.
- Folge 1 (Windsor): 93 % der Aufrufe aus dem Shorts-Feed, nur 51 % "engaged views", 1 Abo je 1.907 Aufrufe, 0 Kommentare, 0 Teilen. Kurve: Verlust im letzten Zehntel (0,75 -> 0,51).
- Der Abonnenten-Weg ist das Nadelöhr: Aufrufe sind da, Abos fehlen.

## Regeln ab Folge 4
1. **Hook**: erster Satz höchstens 9 Wörter, mit der überraschenden Zahl oder einem Gegensatz (z. B. "Eine Billion Sekunden sind über dreißigtausend Jahre."), keine allgemeine Einstiegsfrage. Die Frage kommt danach oder wird durch die Zahl ersetzt.
2. **Schleife**: Der letzte Inhaltssatz führt zum ersten zurück (Wiederholung statt Wegwischen).
3. **Schluss-Test** (Ergebnis in `state/analyse.json` festhalten):
   - Folge 4: kein "Folge mir"-Satz; stattdessen Schleifensatz + Frage an die Zuschauer ("Was schätzt du?"), Karte "Deine Schätzung? Ab in die Kommentare".
   - Folge 5: Schleifensatz + kurzes "Folge mir für mehr Zahlen." (höchstens 5 Wörter).
   - Danach die bessere Variante (mehr Abos je 1.000 Aufrufe, bessere Haltequote) für alle.
4. **Kommentarfrage** in der ersten Zeile der Beschreibung ("Was schätzt du, bevor du die Antwort kennst?").
5. **Titel**: Zahl oder Gegensatz nach vorn, Antwort nicht verraten, endet mit ` #Shorts`.
6. **Vielfalt** (Schutz vor "inauthentic content"-Einstufung): Szenen-Typen und Aufbau pro Folge wechseln, kein reines Wort-Tausch-Muster. Jede Folge braucht eigene Rechnung, eigene Quelle und eine eigene Pointe.
7. **Analyse jeden Lauf**: vor der neuen Folge per Windsor get_data (Felder video, views, engaged_views, average_view_percentage, likes, comments, shares, subscribers_gained) die Zahlen aller Folgen abrufen und in `state/analyse.json` mit Datum ergänzen. Windsor hängt 1 bis 3 Tage nach; Studio-Zahlen des Auftraggebers haben Vorrang.
8. Themen mit starkem Hook zuerst (siehe `state/themen.json`).

## Monetarisierungs-Risiko (zur Beachtung)
- Aussagen zu "inauthentic content" und KI-Stimmen stammen aus Blogs, die auf https://support.google.com/youtube/answer/1311392 und https://support.google.com/youtube/answer/14328491 verweisen. Diese beiden offiziellen Seiten sind noch nicht selbst gelesen: bei Gelegenheit prüfen.
- Als sicher gilt nur: Der Kanal wird als Ganzes geprüft. Gleiches Intro/Outro ist laut den Blogs erlaubt, wenn der Inhalt jeder Folge verschieden ist.

## Offene Entscheidungen des Auftraggebers
- Langformat (z. B. 8 bis 10 Minuten) für die 4.000 Sehstunden, da Shorts-Feed-Stunden nicht zählen.
- Mehr als eine Folge pro Tag (Kosten: ca. 535 Credits je Aufnahme).
- Kanalauftritt (Beschreibung, Banner, Profilbild, Playlist "Zahlen, die man nicht fühlen kann") im Studio manuell pflegen: per Windsor nicht möglich.
