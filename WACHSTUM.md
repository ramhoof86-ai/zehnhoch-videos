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

## Hook 2.0 (ab 2026-12-21, Auftraggeber im Chat; geht Regel 1 vor)
Befund (Windsor, Folgen 1–14, Stand 2026-12-18): Folge 1 hielt 53 % der Zuschauer über die ersten Sekunden ("engaged views" je Aufruf), seitdem meist nur 23–40 %. Folgen mit unter 30 % bekamen vom Feed kaum Aufrufe (Folge 8: 2, Folge 9: 92, Folge 11: 100). 97 % der Aufrufe kommen aus dem Shorts-Feed, also entscheidet die erste Sekunde. Ursachen im Renderer: 0,45 s Stille am Anfang und bis zu 1,5 s Pause an jedem Szenenwechsel, um auf 31 s zu strecken (am 2026-12-21 entfernt). Ursache im Skript: Der erste Satz verrät die ganze Antwort, danach gibt es keinen Grund mehr dranzubleiben.
1. **Sofort-Start**: Das erste Wort fällt bei unter 0,3 s. Im ersten Bild steht schon die große Zahl (counter mit `"static": true`) oder das Rätsel als Titel. Kein Logo, kein Okto-Auftritt vor dem ersten Wort.
2. **Neugier-Lücke**: Der erste Satz (höchstens 8 Wörter) stellt eine kaum glaubliche Behauptung oder einen Gegensatz auf, verrät aber NICHT das Endergebnis. Gut: "Dieses Glas Wasser schlägt den ganzen Ozean." Schlecht: "Alle Menschen passen in einen Würfel unter achthundert Metern." (Antwort schon verraten.) Die genaue Zahl kommt erst im vorletzten Satz.
3. **Bild bewegt sich in der ersten Sekunde** (Zähler läuft, Balken wächst, Zoom). Kein stehendes Titelbild länger als 1 s.
4. **Kürzer**: 18–35 s. Jeder Satz muss etwas Neues bringen; Herleitung in höchstens 3 Schritten.
5. **Schluss**: Der letzte Inhaltssatz führt zum ersten Satz zurück (Schleife). Danach "Folge mir für mehr Zahlen." (höchstens 5 Wörter) und die Kommentarfrage als Karte.
6. **Titel**: Behauptung oder Gegensatz, Ergebnis nicht verraten, keine Wiederholung von "Wie kommt das?" in zwei Folgen hintereinander.
7. **Messen**: In `state/analyse.json` je Folge `engaged_views / views` eintragen (Ziel: über 45 %). Nach 5 Folgen mit Hook 2.0 vergleichen und in `lauf-log/` festhalten, was gewirkt hat.

### Hook 2.0, Anpassung Wochenkontrolle 2026-12-27 (Windsor last_29dT, Folgen 1–18 bewertet, 19/20 zu jung)
Befund: Bildsystem 2.0 wirkt. Folgen 17+18 halten 60,1 % (engaged/views) gegen 38,4 % bei Folgen 2–16 und holen im Schnitt 1.154 statt 574 Aufrufe. Abos weiter sehr wenig (7 in 18 Folgen), deshalb dort keine Regel aus so kleinen Zahlen.
8. **Länge höchstens 28 s** (letztes Wort spätestens bei 27 s, Text 55–70 Wörter). Zahlen: Folgen mit ≤ 30 s (15–18) halten 53,2 % und holen Ø 1.041 Aufrufe, 1,2 Abos je 1.000; Folgen mit ≥ 34 s (8–14) halten 37,7 %, Ø 357 Aufrufe, 0,4 Abos je 1.000. Ist die Aufnahme länger als 28 s, vor dem Rendern den Text kürzen (neue Aufnahme nur, wenn der Text vor der Aufnahme schon zu lang war: vorher Wörter zählen).
9. **Einstieg und Titel im "Dies…"-Muster**: Satz 1 beginnt mit "Dieser/Diese/Dieses" + dem Ding, das im ersten Bild zu sehen ist, + eine unmögliche Eigenschaft ("Dieses Auto fährt vorwärts."). Titel = dieses Ding + Gegensatz + "Warum?" (z. B. "Das Auto fährt vorwärts. Warum drehen die Räder rückwärts?"). Zahlen: Titel/Einstieg im Muster (Folgen 16–18) halten 56,5 %, Ø 1.102 Aufrufe; Titel mit "Wie kommt das?" (9–11) 35,2 %, Ø 230 Aufrufe; Muster "Zahl: Frage?" (2–5, 7, 8, 12–15) 37,2 %, Ø 635. "Wie kommt das?" und "Zahl + Doppelpunkt + Frage" nicht mehr verwenden.
10. **Themen: sichtbares Alltagsrätsel statt Zähl- oder Größenvergleich.** Schwächste Folgen waren Zählthemen über Körper und Moleküle: Zellen (8) 2 Aufrufe, Herzschläge (9) 22,3 % / 94 Aufrufe, Moleküle (11) 22,3 % / 103 Aufrufe. Solche Themen (DNA-Länge, Zellen, Atome zählen) bleiben zurückgestellt.

### Hook 2.0, Regel 11 "Zweiter Knall" (2026-12-27, Auftraggeber im Chat: Videos optimieren)
Befund (Windsor, audience_watch_ratio, Folgen 16, 17, 18): In allen drei Folgen fällt die Kurve zwischen 15 % und 35 % der Laufzeit am stärksten (Folge 16: 98 -> 53, Folge 17: 110 -> 56, Folge 18: 101 -> 53), also etwa Sekunde 4 bis 10. Dort beginnt jeweils die Erklärung. Folge 18 (lange Ursachenkette Pupille, Druck, Fasern) verliert danach weiter bis 21 % zur Hälfte der Zeit, Folge 17 (eine einzige sichtbare Ursache) hält 50 bis 41 %.
11. **Sekunde 4 bis 10 = zweiter Knall statt Erklärung.** Nach dem Rätsel (Satz 1 bis 3) folgt kein Erklärsatz, sondern ein sichtbares Experiment mit neuer Überraschung, das das Rätsel verschärft (Feld `zweiter_knall` in `state/themen.json`; Muster: Folge 21, Satz 4 und 5: Okto knüllt das Schiff zusammen, und es sinkt). Die Erklärung beginnt erst danach und hat genau EINE Ursache in höchstens 3 Sätzen, keine Ursachenkette, keine Fachwörter.
12. **Messen:** Bei der Wochenkontrolle elapsed_video_time_ratio + audience_watch_ratio je Folge abrufen (Filter video) und den Wert bei 35 % der Laufzeit in `state/analyse.json` eintragen. Ausgangswert 53 bis 56 %. Nach 4 Folgen mit Regel 11 vergleichen; hilft sie nicht, ehrlich melden und ändern.

## Monetarisierungs-Risiko (zur Beachtung)
- Aussagen zu "inauthentic content" und KI-Stimmen stammen aus Blogs, die auf https://support.google.com/youtube/answer/1311392 und https://support.google.com/youtube/answer/14328491 verweisen. Diese beiden offiziellen Seiten sind noch nicht selbst gelesen: bei Gelegenheit prüfen.
- Als sicher gilt nur: Der Kanal wird als Ganzes geprüft. Gleiches Intro/Outro ist laut den Blogs erlaubt, wenn der Inhalt jeder Folge verschieden ist.

## Offene Entscheidungen des Auftraggebers
- Langformat (z. B. 8 bis 10 Minuten) für die 4.000 Sehstunden, da Shorts-Feed-Stunden nicht zählen.
- Mehr als eine Folge pro Tag (Kosten: ca. 535 Credits je Aufnahme).
- Kanalauftritt (Beschreibung, Banner, Profilbild, Playlist "Zahlen, die man nicht fühlen kann") im Studio manuell pflegen: per Windsor nicht möglich.

## Bildsystem 2.0 (ab 2026-12-23, Auftraggeber im Chat)
Ab Folge 17 gezeichnete Alltagsrätsel statt Zahlen-Karten (Regeln: PRODUKTION.md, erster Abschnitt). Die Hook-Regeln 1, 3, 4 und 7 oben gelten weiter.
- Vergleichswerte der alten Folgen: Halte-Quote meist 23–40 %, 6 Abonnenten nach 16 Folgen, meist 400–800 Aufrufe.
- Auswertung nach 6 Folgen im neuen Stil: Halte-Quote (Ziel über 45 %), Aufrufe, Abos je 1.000 Aufrufe, neu gegen alt. Ergebnis ehrlich an den Auftraggeber melden, auch wenn es nicht besser ist.
- Die Wochenkontrolle darf Tempo, Themen und Einstiege anpassen, aber nicht zum Kartenstil zurückkehren.
