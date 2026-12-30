# Zehnhoch: Ablauf eines täglichen Laufs

## BILDSYSTEM 2.1 – PFLICHT AB 2026-12-30 (Auftraggeber im Chat: "Du sollst die Videos besser machen")
Ergänzt Bildsystem 2.0 und geht ihm bei Widerspruch vor. Anlass: Folge 23 (Blitz/Donner) hielt nur 47,3 % der Wiedergabedauer und stand nach 16 h bei 489 Aufrufen (Rang 8 von 10), Folge 22 (Löffel) hielt 57,6 % bei 1.055 Aufrufen nach 40 h (Studio-Screenshot 2026-12-30; Zeiträume nicht gleich lang, die Haltequote ist aber klar niedriger). Ursachen sind Vermutungen aus dem Vergleich der Szenen, nicht belegt:
1. **Das Rätsel bleibt von Sekunde 0 bis zum letzten Satz im Bild.** Nichts Wesentliches verblasst oder verschwindet in den ersten 3 s (Folge 23: Blitz nach 0,5 s ausgeblendet, danach leere Wolke). Die Hauptfigur des ersten Bildes ist in Szene 1 und im Schlussbild gleich groß und gleich hell.
2. **Zweiter Knall = Okto macht es sichtbar mit einem Alltagsgegenstand** (Löffel raus und rein, Schraube und Schiff), KEIN Diagramm. Keine Wettlauf-Bahnen, Balken, Pfeile oder Zähl-Sterne als Hauptbild. Okto greift den Gegenstand an und der Gegenstand verändert sich vor den Augen.
3. **Vorschaubild:** Das Bild bei 0,3 s ist das Vorschaubild und muss allein verständlich sein: großes Ding, eine Figur, kein Text außer dem Comic-Wort. Vor dem Upload `bild-00.xx.png` bei 0,3 s ansehen; ist es schwach, Szene 1 umbauen.
4. **Themen:** nur Dinge, die man in der Hand hat oder täglich sieht (Löffel, Schiff, Mond, Räder), nicht Wetter/Abstraktes. Ein Thema, das jeder schon als "Faustregel" kennt (Sekunden zählen), nur nehmen, wenn die Überraschung woanders liegt.
5. **Prüfung vor dem Upload zusätzlich:** Kontrollbogen aus dem fertig gerenderten Video (nicht nur lokale Probe) und Wert "Szene 1 ab Bild 1 zeigt das Rätsel in Bewegung" abhaken; Ergebnis in `lauf-log/`.
6. **Messen:** Im nächsten Lauf per Windsor (oder Studio-Zahlen des Auftraggebers) Haltequote und Aufrufe von Folge 22 und 23 vergleichen, in `state/analyse.json` eintragen. Hilft 2.1 nicht (Haltequote unter 50 %), ehrlich melden und weiter ändern.

## BILDSYSTEM 2.0 – PFLICHT AB 2026-12-23 (Auftraggeber im Chat: "Benutze alles weiter so, aber ändere die Videos")
Geht allen älteren Angaben zu Bild, Szenentypen, Themen und Schlusssatz in dieser Datei, in WACHSTUM.md und im Aufgabentext vor. Unverändert bleiben: Stimme, Uhrzeiten, Veröffentlichung, Credits-, Quellen- und Affiliate-Regeln. Gilt für die Shorts; Langvideos sind seit 2026-12-23 ausgesetzt.

**Warum:** 60–77 % wischen in den ersten Sekunden weg. Die alten Folgen bestanden aus Zählern, Karten und Balken auf dunkelblauem Grund und wirkten wie eine Präsentation.

**Themen:** Alltagsrätsel, die jeder schon gesehen hat ("Warum drehen sich Räder im Film rückwärts?"), mit einer Antwort, die man ZEIGEN kann. Zahlen sind nur noch Zutat. Nächstes Thema aus `state/themen.json`.

**Feste:** Einträge unter `feste` in `state/themen.json` gehören zu genau einem Datum: an diesem Tag verwenden (Skript nach `episodes/folge-NN.py` kopieren), sonst nie. Der 25.12.2026 hat dafür eine eigene einmalige Aufgabe.

**Bild:**
- Jede Folge ist ein eigenes Python-Skript `episodes/folge-NN.py` mit eigens gezeichneten Szenen. Vorlage: `episodes/folge-21.py` (auch `folge-17.py`), Bausteine: `tools/szene.py`. Die Typen counter, cards, bars, timeline, board aus `render.py` NICHT mehr verwenden (render.py liefert nur noch Zeitplanung und Ton).
- Stil: bunter Comic, knallige Neonfarben, dicke dunkle Kontur (TINTE), Rasterpunkte, schräge fette Schrift mit Kontur. Jede Szene hat eine andere Grundfarbe.
- Szene 1 zeigt ab Bild 1 das Rätsel selbst, groß und in Bewegung. Kein Titelbild, kein Logo.
- Keine Textkästen, keine Tabellen, keine Balken. Höchstens EIN Comic-Wort pro Szene ("DANEBEN!"), höchstens 12 Zeichen bei Größe 112. Wörter NACH `zoom()` setzen, sonst werden sie abgeschnitten.
- Okto spielt mit (fährt das Auto, öffnet das Glas), statt nur unten zu stehen.
- Alle 2 bis 3 Sekunden passiert etwas Neues. Schlussbild führt in Szene 1 zurück (Schleife).
- Bildfläche: Wichtiges zwischen y 180 und y 1550, Untertitel macht `szene.py` selbst (y 1430).
- Jede Folge neue Zeichnungen und ein neuer Aufbau; nicht nur Wörter in folge-17.py austauschen.

**Text (geändert 2026-12-27, Wochenkontrolle, Zahlen in WACHSTUM.md Hook 2.0 Regel 8–10):** 55–70 Wörter, 9–11 kurze Sätze, gesprochen höchstens 28 s. Satz 1 höchstens 6 Wörter und beginnt mit "Dieser/Diese/Dieses" + dem Ding im ersten Bild, Satz 2 der Widerspruch. Titel: das Ding + Gegensatz + "Warum?" + ` #Shorts`; nie "Wie kommt das?". Letzter Satz: "Folge mir für mehr Rätsel." Zahlwörter ausschreiben und in `ZEIGE` die Ziffer für den Untertitel hinterlegen. SAETZE im Skript = gesprochener Text, Wort für Wort.

**Aufbau (Pflicht ab 2026-12-27, WACHSTUM.md Regel 11):** Satz 1–3 Rätsel, Satz 4–5 "zweiter Knall" (sichtbares Experiment mit neuer Überraschung, Feld `zweiter_knall` in `state/themen.json`; nur, wenn es belegt und physikalisch richtig ist, sonst ein anderes), Satz 6–8 genau eine Ursache, Satz 9–10 Schleife zum Anfang, dann Schlusssatz. Beste Vorlage: `episodes/folge-21.py`.

**Ablauf (ersetzt Schritt 5 und 7, Rest bleibt):**
0. **Hat der Eintrag in `state/themen.json` ein Feld `fertig`, ist das Video schon vertont, gerendert und geprüft:** KEINE neue Aufnahme, KEIN neues Rendern (kostet Credits). Mit `creative_get_flow_run_status` (flow_id, session_ids=[session_id]) die frische `content_url` von `generation_id` holen und diese hochladen (Schritt 9). Ist sie nicht mehr abrufbar: nur den Knoten `knoten` mit `creative_run_flow_nodes` neu laufen lassen.
1. Gibt es ein fertiges Skript (Feld `skript`), dieses verwenden und nur Quellen und Text gegenprüfen. Sonst neu schreiben.
2. VOR der Aufnahme: `python3 episodes/folge-NN.py --bilder <ordner>`, `kontaktbogen.png` mit Read ansehen und verbessern, bis nichts abgeschnitten ist und man das Rätsel ohne Ton versteht. Das kostet keine Credits.
3. Aufnahme nach Schritt 6. Wortzeiten ohne die Audio-Tags als `episodes/folge-NN.words.json` speichern.
4. Rendern im Flow (am 2026-12-23 erprobt): `render.py`, `szene.py`, `maskottchen.py`, `folge-NN.py` und die Wortzeiten je als Textknoten (`creative_add_flow_asset_node`, modality text). `inline_text` kann auf die Datei verweisen: `sha256:<hash>:<absoluter Pfad>` (Dateien ab 2.000 Zeichen, kein base64, kein gepacktes Archiv). Dann ein Sandbox-Knoten (`eleven_sandbox`, size large, timeout 180, Label nötig) mit assets voice (audio) sowie words, render_py, szene_py, okto_py, folge_py (text), per `creative_connect_flow_nodes` mit target_port verbinden. Skript: Dateien aus `$RENDER_PY_FILE` usw. als render.py, szene.py, maskottchen.py, folge.py in einen Ordner kopieren, `python3 folge.py "$VOICE" "$WORDS_FILE" "$TMP/r"`, `cp "$TMP/r/video.mp4" "$OUT/folge.mp4"`. Dauert rund 1 bis 2 Minuten. `creative_execute_sandbox` nimmt keine Textknoten an.
   **Ton nie schneiden:** keine Pausen einfügen, nichts dehnen. Eingefügte Pausen schnitten in Wortanfänge, die Stimme hackte (2026-12-23). Vor dem Upload die Tonspur in 0,1-s-Abschnitten mit der Aufnahme korrelieren: jeder Abschnitt über 0,95, fester Versatz 50 ms.
5. Zusätzlich lokal mit den echten Wortzeiten und einem Platzhalter-Ton rendern und Standbilder ansehen (Szenenwechsel passen zum Gesprochenen).
6. Scheitert das neue System zweimal: NICHT auf den alten Kartenstil ausweichen, nicht veröffentlichen, Fehler in `lauf-log/` und per PushNotification melden.

Kanal: "Zehnhoch – Zahlen, die man nicht fühlen kann" (deutsch, YouTube Shorts, 9:16, 18–35 s).

**NEU ab 2026-12-21 (Auftraggeber im Chat): Hook-Regeln (`WACHSTUM.md`, Abschnitt "Hook 2.0") sind Pflicht. NEU ab 2026-12-23 (Auftraggeber im Chat): Amazon-Links stehen nur noch in Langvideos und im Kanalprofil, NICHT mehr in Shorts (dort nicht anklickbar), siehe "Affiliate-Regel".** Grund: Seit Folge 3 wischen 60–77 % der Zuschauer in den ersten Sekunden weg; der Kanal soll zudem über Amazon-Affiliate-Links Geld einbringen.
Jeder Lauf ist eine neue Sitzung ohne Gedächtnis. Alles Dauerhafte steht in diesem Repository
(ramhoof86-ai/zehnhoch-videos): `state/folgen.json`, `state/themen.json`, `state/stimmprofil.json`,
`state/modus.json`, `tools/render.py`, `episodes/`, `lauf-log/`.

**Wachstumsregeln (Hook, Schleife, Schluss-Test, Analyse jeden Lauf): siehe `WACHSTUM.md`; sie gelten ab Folge 4 und gehen dem Satz zum letzten "Folge mir"-Satz unten vor.**

**Freitag (ab 2026-12-23, Auftraggeber im Chat):** Das Langvideo ist ausgesetzt, bis es im Bildsystem 2.0 läuft (Aufgabe "Zehnhoch Wochenvideo" pausiert). Der Tageslauf läuft derzeit Samstag bis Donnerstag; freitags erscheint nichts, solange der Auftraggeber keinen Freitags-Short freigibt. Startet der Lauf an einem Freitag, macht er einen normalen Short.

## Harte Regeln
- Stimme: nur die Stimme aus `state/stimmprofil.json` (voice_id V0F28cOOP3tX9DJ9XoxM, Modell eleven_v4, eine Aufnahme `generations_count 1`). Bei Ausfall der Stimme oder des Modells: NICHT veröffentlichen, NICHT auf eine andere Stimme wechseln, Grund in `lauf-log/` eintragen, Lauf beenden.
- **Veröffentlichung (ab 2026-12-12, Auftraggeber im Chat; ersetzt die Freigabe-Regel vom 2026-12-07):** Der Lauf veröffentlicht die Folge selbst und automatisch, ohne Freigabe. Er lädt bis spätestens 16:50 Uhr Europe/Berlin hoch, zunächst `privacy_status private` mit `publish_at` = heute 17:00 Uhr Europe/Berlin (YouTube stellt dann selbst auf öffentlich). Wird `publish_at` abgelehnt: nach erfolgreichem Upload per `update_video_details` sofort `public` setzen. Die Qualitätsprüfung (Schritt 8) muss vorher bestanden sein; besteht sie nicht, nicht veröffentlichen, sondern melden.
- Pro Lauf höchstens eine Veröffentlichung. Ist heute (Europe/Berlin) schon eine Folge mit `datum` von heute und Status `oeffentlich` eingetragen: nichts tun.
- Jede Kernzahl der Folge hat eine Quelle (Link in `quellen`). Ohne belegbaren Fakt keine Folge.
- Nie eine Aufnahme zweimal erzeugen "zum Probieren" (jede kostet Credits). Nie einen Upload wiederholen, ohne vorher zu prüfen, ob die Folge schon online ist.
- Skript fürs Ohr: kein "Wusstest du schon", direkt beginnen, enden, wenn die Frage beantwortet ist; letzter Satz siehe Bildsystem 2.0. Zahlen im gesprochenen Text ausschreiben (viereinhalb, einundzwanzig), keine Abkürzungen. Gesprochen 55–70 Wörter, höchstens 28 s (seit 2026-12-27; kürzer ist besser, nie mit Pausen strecken).

## Schritte
1. **Start**: Repository bereitstellen: liegt es schon im Arbeitsordner (git remote zeigt auf ramhoof86-ai/zehnhoch-videos), `git pull --rebase`; sonst add_repo (ramhoof86-ai/zehnhoch-videos, access push), klonen, register_repo_root. `state/modus.json` lesen. Bei `"testlauf": true`: nur die Zugriffe prüfen (Repo schreiben, ElevenLabs `creative_get_available_assets`, Windsor `get_connectors` und `get_data`, Datum und Uhrzeit in Europe/Berlin) und in `lauf-log/testlauf.md` berichten, sonst nichts erzeugen, nichts veröffentlichen, nichts bezahlen. Liegt das heutige Datum (Europe/Berlin) vor `start_ab`: nichts tun und beenden.
2. **Offener Upload / bereite Folge**:
   - Eintrag mit Status `upload_gestartet` ohne `video_id`: mit Windsor get_data (connector youtube, account 160236, Felder video_title, privacy_status, videourl, published_at, date_preset last_30d) nach dem Titel suchen. Gefunden: ID eintragen, ggf. Sichtbarkeit korrigieren (siehe Schritt 10), Lauf beenden. Nicht gefunden: Eintrag auf `fehlgeschlagen` setzen und mit neuer Folge weitermachen.
   - Eintrag mit Status `bereit_privat`, `bereit_privat_ungeprueft`, `eingeplant` oder `bereit_privat` mit `video_id`: per Windsor get_data die Sichtbarkeit prüfen. Ist sie `public`: Status `oeffentlich` und `datum` nachtragen und mit der neuen Folge weitermachen. Ist sie noch `private` (Planzeit nicht erreicht oder nicht gesetzt): ist die Planzeit 17:00 Uhr schon vorbei, per `update_video_details` auf `public` setzen; sonst nichts tun. Keine zweite Folge für denselben Tag.
3. **Thema**: aus `state/themen.json` ("vorgemerkt") das nächste Thema nehmen oder ein neues wählen, das nicht in `verbraucht` oder `folgen.json` steht. Konkrete Frage pro Folge. Das Thema vor der Produktion in `folgen.json` (Status `in_arbeit`) eintragen.
4. **Recherche** (WebSearch/WebFetch): für jede Zahl eine Primär-/Behördenquelle (USGS, NASA, ICS, Fachartikel mit DOI). Zahlen selbst nachrechnen (Python). Unklare oder strittige Werte weglassen oder als "rund" sprechen. Quellenlinks merken.
5. **Skript + Szenenbeschreibung**: 7–10 Sätze, 3–5 Szenen. `episodes/folge-NN.json` anlegen (Format wie `episodes/folge-02.json`): `sentences` mit `text` (genau der gesprochene Text, ohne Tags) und `sub` (Untertitel, höchstens 2 Zeilen mit `\n`), `scenes` mit `first` (Index des ersten Satzes der Szene) und Typ `counter`, `timeline`, `cards` oder `bars` (Parameter siehe `tools/render.py`). Letzte Szene `cards` mit `"brand": true`.
6. **Stimme**: `creative_create_flow` (Name = Folge). `creative_generate_speech` mit flow_id, model_id eleven_v4, voice_id aus dem Profil, generations_count 1 und Prompt = `[curious, lively] ` + gesprochener Text (nach der Frage eines Satzes ggf. ` [short pause] `). Danach `creative_get_flow_run_status` abfragen, bis fertig. Merken: Audio-`node_id`, `generation_id`, Wörterliste (nur `text` und `start`).
7. **Video** (der Download der Audiodatei ist aus der Sitzung gesperrt; deshalb wird im ElevenLabs-Flow gerendert): `creative_add_flow_node` mit node_type `sandbox`, model_id `eleven_sandbox`, `size: large`, `timeout_seconds: 180`, Label z. B. "Folge NN rendern". Eingaben (assets): `voice` = Audio (mit `creative_connect_flow_nodes`, target_port `voice`, Quelle = TTS-Knoten), Text-Eingaben mit `reference.inline_text`: `render_py` (Inhalt von `tools/render.py`, unverändert), `episode` (Inhalt von `episodes/folge-NN.json`), `words` (die Wörterliste als JSON `[{"text":..,"start":..}]`). Ausgabe `{"filename":"folge.mp4","content_schema":{"type":"video"}}`. Skript:
   `set -euo pipefail` / `python3 "$RENDER_PY_FILE" "$VOICE" "$WORDS_FILE" "$EPISODE_FILE" "$TMP/r" >&2` / `cp "$TMP/r/video.mp4" "$OUT/folge.mp4"`.
   Mit `creative_run_flow_nodes` starten, per `creative_get_flow_run_status` abwarten. Ergebnis: `content_url` des Videos (zeitlich begrenzt gültig, sofort hochladen) plus `duration_secs`, `width`, `height`.
8. **Prüfung** (alles muss bestehen, sonst Fehler beheben und neu rendern – höchstens 2 Wiederholungen des Renderns, die Aufnahme bleibt dieselbe, nur bei falschem gesprochenem Text eine neue Aufnahme):
   - Dauer 18–30 s (Ziel höchstens 28 s, seit 2026-12-27; über 30 s nur ausnahmsweise mit Begründung im Lauf-Log), 1080×1920, Video- und Audiospur vorhanden.
   - Hook 2.0 (WACHSTUM.md): erstes gesprochenes Wort bei unter 0,3 s, im ersten Bild steht schon die große Zahl oder das Rätsel, erster Satz höchstens 8 Wörter, Pointe nicht im ersten Satz verraten.
   - Stimme: in der Generierung der Aufnahme steht die voice_id aus dem Profil.
   - Aussprache: `creative_transcribe_audio` (model eleven_scribe_v1) auf dem Audio-Knoten; Zahlen und Namen mit dem Skript vergleichen.
   - Verständlichkeit: Sätze kurz, Zahlen ausgeschrieben, Frage in den ersten 5 Sekunden, Antwort am Ende.
   - Untertitel: stammen aus den Wortzeiten (Beginn je Satz); zusätzlich ein Kontrollbogen: zweiten Sandbox-Knoten mit `clip` = Video bauen, der mit ffmpeg 12 Bilder zu einem Bild kachelt (Ausgabe .png), mit `creative_get_generations` ansehen: Text lesbar, nichts abgeschnitten, Untertitel nicht im unteren YouTube-Bereich (y > 1600), Inhalt passt zum Gesprochenen.
   - Fakten: jede Zahl im Video gegen die Quelle und die Rechnung aus Schritt 4.
9. **Upload** (Der Lauf startet um 15:00 Uhr Europe/Berlin (Auftraggeber, 2026-12-13: früher beginnen, damit die Recherche Zeit hat); der Upload soll bis 16:50 Uhr fertig sein; Veröffentlichung 17:00 Uhr über `publish_at`; die Adresse aus Schritt 7 läuft ab, deshalb unmittelbar vor dem Upload `creative_get_flow_run_status` erneut abfragen und die frische `content_url` nehmen; vorher in `folgen.json` Status `upload_gestartet` mit Titel eintragen, committen und pushen): Windsor `execute_action` connector `youtube`, action `upload_video`, account `160236`, params: `video_url` = content_url, `title` (≤ 100 Zeichen, Frage oder Aussage, endet mit ` #Shorts`), `description` (Zusammenfassung, Rechnung, Quellenlinks, "Zehnhoch: Zahlen, die man nicht fühlen kann.", Hashtags; Amazon-Links und Profil-Hinweis nur nach der "Affiliate-Regel" unten), `tags`, `made_for_kids: false`, `privacy_status: private`, `publish_at` = heutiges Datum 17:00 Uhr Europe/Berlin (ISO 8601 mit Offset, z. B. 2026-12-13T17:00:00+01:00). Nur ein Versuch; bei Fehler erst Schritt 2 (offener Upload) prüfen, dann höchstens ein zweiter Versuch.
10. **Sichtbarkeit prüfen**: Antwort des Uploads und Windsor get_data (Felder video_title, privacy_status, videourl; Daten kommen aus dem Zwischenspeicher und können hinterherhinken). Ziel ist `private` mit Planzeit 17:00 Uhr (oder bereits `public`). Zeigt es `unlisted`: update_video_details korrigieren. Ist das Video noch nicht in der Liste: Status `bereit_privat_ungeprueft` und beim nächsten Lauf in Schritt 2 nachprüfen.
11. **Speichern**: `state/folgen.json` (nr, thema, titel, status `eingeplant` (Planzeit 17:00 Uhr gesetzt; erst öffentlich, wenn Windsor `public` zeigt, dann `oeffentlich`), video_id, link, datum = heutiges Datum, quellen), `state/themen.json` (Thema nach `verbraucht`), `episodes/folge-NN.json`, kurzer Bericht in `lauf-log/JJJJ-MM-TT.md`. Committen und pushen (`git -c push.negotiate=true push origin HEAD`); Commit-Nachrichten enden mit den Attributionszeilen aus dem System-Hinweis.
12. **Abschluss**: PushNotification an den Auftraggeber (Push aufs Handy; der erste Satz wird zum Banner und muss ohne Öffnen verständlich sein, z. B. "Folge eingeplant, erscheint um 17:00 Uhr: <Thema>."; danach Link und Kurzinfo). Bei Fehlern entsprechend zuerst der Fehler: "Folge NICHT bereit: <Grund>." Genauso bei Langvideos (LANGFORM.md). Kurzbericht: Thema, Link, Sichtbarkeit, Credits (ca. 470 pro Folge), Auffälligkeiten.

## Affiliate-Regel (Auftraggeber 2026-12-23, ersetzt die Regel vom 2026-12-21)
YouTube macht Links in Beschreibungen und Kommentaren von Shorts nicht anklickbar (https://support.google.com/youtube/answer/13748639). Deshalb:
- **Shorts:** KEINE Amazon-Links in der Beschreibung. Steht in `state/modus.json` `"profil_links_gesetzt": true`, kommt ans Ende der Beschreibung genau diese Zeile: `🛒 Bücher & Teleskope zum Thema: Affiliate-Links im Kanalprofil (Werbung)`. Steht dort `false`, die Zeile weglassen (sonst verweist sie ins Leere). Den Schalter nie selbst umstellen, außer die Links wurden im Kanalprofil nachgesehen.
- **Langvideos:** Affiliate-Block nach der Vorlage unten bleibt Pflicht.
- Bestehende Shorts nicht ändern und nicht nachrüsten.

### Affiliate-Block (nur Langvideos)
Amazon-PartnerNet-Tracking-ID: `phinuatray-21` (gehört dem Auftraggeber). Nur Amazon-Suchlinks verwenden, keine einzelnen Produkte (die können ausverkauft sein). Zwei Links, passend zum Thema der Folge, Suchbegriff mit `urllib.parse.quote_plus` kodieren:

```
🛒 Passend zum Video (Affiliate-Links*):
▸ <Kategorie 1>: https://www.amazon.de/s?k=<suchbegriff>&tag=phinuatray-21
▸ <Kategorie 2>: https://www.amazon.de/s?k=<suchbegriff>&tag=phinuatray-21

*Kaufst du über diese Links, bekomme ich eine kleine Provision. Für dich ändert sich am Preis nichts.
```
Bewährte Zuordnung: Weltall/Sonne/Sterne → "weltall buch" + "teleskop einsteiger"; Zahlen/Mathe → "zahlen wissen buch" + "mathe rätsel buch"; Körper → "menschlicher körper sachbuch" (+ "mikroskop einsteiger" bei Zellen); Ozean → "tiefsee ozean buch"; Chemie → "chemie experimentierkasten"; Erdgeschichte → "erdgeschichte buch" + "dinosaurier sachbuch"; Geografie → "weltatlas". Keine Medikamente, keine Waffen, keine Produkte für Kinder unter 3 Jahren. Nach dem Upload eines Langvideos per get_data (Feld video_description) prüfen, dass `tag=phinuatray-21` in der Beschreibung steht; fehlt er, per `update_video_details` nachtragen.

## Kosten pro Folge (Stand 2026-12-06)
ElevenLabs: Sprachaufnahme ca. 440–470 Credits (ca. 9 US-Cent), Rendern im Flow (Sandbox) einige Credits, Transkription geringfügig. Windsor: Upload über den YouTube-Anschluss, Tageskontingent der YouTube-Schnittstelle (ein Upload kostet ca. 1600 von 10 000 Einheiten). GitHub: kostenlos.
