# Wochenkontrolle 2026-12-27

Quelle: Windsor (youtube, Konto 160236, last_29dT). Folgen 19 (25.12.) und 20 (26.12.) sind noch nicht in den Daten und werden nicht bewertet. Folge 18 ist erst 3 Tage alt, die Zahlen können noch steigen.

## Zahlen je Folge (Halte-Quote = engaged_views / views)
| Nr | Datum | Länge | Aufrufe | Halte-Quote | Ø gesehen | Likes | Abos | Abos/1.000 |
|---|---|---|---|---|---|---|---|---|
| 1 | 06.12. | 31 s | 2.182 | 52,6 % | 94,5 % | 21 | 1 | 0,46 |
| 2 | 07.12. | 31 s | 1.219 | 39,7 % | 64,2 % | 8 | 0 | 0 |
| 3 | 08.12. | 31 s | 515 | 28,7 % | 55,4 % | 3 | 0 | 0 |
| 4 | 09.12. | 32 s | 801 | 44,6 % | 47,9 % | 5 | 0 | 0 |
| 5 | 10.12. | 40 s | 370 | 32,2 % | 56,2 % | 2 | 0 | 0 |
| 6 (lang) | 11.12. | 4:21 | 8 | 75,0 % | 22,9 % | 1 | 0 | 0 |
| 7 | 12.12. | 32 s | 774 | 26,9 % | 48,1 % | 2 | 0 | 0 |
| 8 | 14.12. | 36 s | 2 | 50,0 % | 44,7 % | 0 | 0 | 0 |
| 9 | 15.12. | 36 s | 94 | 22,3 % | 33,4 % | 1 | 0 | 0 |
| 10 | 16.12. | 34 s | 493 | 40,4 % | 70,1 % | 4 | 0 | 0 |
| 11 | 17.12. | 40 s | 103 | 22,3 % | 42,5 % | 0 | 0 | 0 |
| 12 | 18.12. | 38 s | 587 | 37,1 % | 38,6 % | 1 | 0 | 0 |
| 13 | 19.12. | 38 s | 751 | 41,1 % | 39,6 % | 4 | 1 | 1,33 |
| 14 | 20.12. | 36 s | 472 | 36,7 % | 42,5 % | 0 | 0 | 0 |
| 15 | 21.12. | 29 s | 856 | 40,1 % | 48,2 % | 3 | 2 | 2,34 |
| 16 | 22.12. | 30 s | 1.000 | 48,4 % | 51,9 % | 5 | 1 | 1,00 |
| 17 | 23.12. | 26 s | 1.283 | 57,8 % | 61,0 % | 8 | 0 | 0 |
| 18 | 24.12. | 28 s | 1.024 | 63,0 % | 49,0 % | 13 | 2 | 1,95 |

Verkehrsquellen (29 Tage): Shorts-Feed 11.970 von 12.534 Aufrufen (95,5 %), Suche 218, andere YouTube-Seiten 221, Kanalseite 84, Abonnenten 22.

## Befund
- Bildsystem 2.0 wirkt: Folgen 17+18 halten 60,1 % gegen 38,4 % (Folgen 2–16) und holen im Schnitt 1.154 statt 574 Aufrufe. Ziel "über 45 %" erstmals deutlich erreicht. Erst 2 Folgen im neuen Stil bewertet; die Auswertung nach 6 Folgen (WACHSTUM.md) steht noch aus.
- Länge: ≤ 30 s (15–18) 53,2 % / Ø 1.041 Aufrufe / 1,2 Abos je 1.000; ≥ 34 s (8–14) 37,7 % / Ø 357 / 0,4.
- Titel/Einstieg "Dieser/Dieses …" (16–18): 56,5 %, Ø 1.102 Aufrufe. "Wie kommt das?" (9–11): 35,2 %, Ø 230. "Zahl: Frage?": 37,2 %, Ø 635.
- Beste Folge der Woche (21.–24.12.): Folge 18 Rentieraugen (63,0 % Halte-Quote, 13 Likes, 2 Abos). Meiste Aufrufe: Folge 17 Räder (1.283, 57,8 %), aber 0 Abos.
- Schwächste Folge der Woche: Folge 15 Erde/Sonne (40,1 %); über alle: Zählthemen 8, 9, 11 (Zellen, Herz, Moleküle).
- Abos insgesamt sehr wenig (7 in 29 Tagen laut Windsor); zu wenig Daten für eine Abo-Regel. Folge 18 behält in der Mitte schlechter (Ø 49 % gesehen) als Folge 17 (61 %) trotz besserem Einstieg.

## Umgesetzt
1. WACHSTUM.md Hook 2.0, neue Regel 8: höchstens 28 s, 55–70 Wörter. PRODUKTION.md (Text, harte Regel, Prüfung Schritt 8: 18–30 s) angepasst.
2. WACHSTUM.md Regel 9 + PRODUKTION.md: Satz 1 und Titel im "Dies…"-Muster mit "Warum?"; "Wie kommt das?" und "Zahl: Frage?" nicht mehr.
3. WACHSTUM.md Regel 10 + state/themen.json: Zählthemen bleiben zurückgestellt (DNA-Hinweis ergänzt); 5 neue Alltagsrätsel vorgemerkt (Löffel im Glas, rohes/gekochtes Ei, beschlagener Spiegel, Flug nach Osten, Himmelsblau/Abendrot), Duschvorhang-Hook ins Muster gebracht.
- tools/render.py: nicht geändert (Bild kommt seit Bildsystem 2.0 aus szene.py; PAD_START 0,05 s und gap 0,3 s sind schon knapp, keine Zahl spricht für eine Änderung). Kein Testrender nötig.
- state/analyse.json: Wochenkontrolle mit allen Zahlen ergänzt.

## Affiliate
- Einziges Langvideo (Folge 6, bpL-SrM4lYc): `tag=phinuatray-21` steht in der Beschreibung (Weltall-Bücher, Teleskope). Nichts geändert.
- state/modus.json: `profil_links_gesetzt` ist false: Links im Kanalprofil fehlen noch (muss Ray im Studio setzen).
- Shorts nicht angefasst. Keine Einnahmen belegt.
