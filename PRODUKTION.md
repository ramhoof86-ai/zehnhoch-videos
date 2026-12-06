# Zehnhoch: Ablauf eines täglichen Laufs

Kanal: "Zehnhoch – Zahlen, die man nicht fühlen kann" (deutsch, YouTube Shorts, 9:16, 30–45 s).
Jeder Lauf ist eine neue Sitzung ohne Gedächtnis. Alles Dauerhafte steht in diesem Repository
(ramhoof86-ai/zehnhoch-videos): `state/folgen.json`, `state/themen.json`, `state/stimmprofil.json`,
`state/modus.json`, `tools/render.py`, `episodes/`, `lauf-log/`.

## Harte Regeln
- Stimme: nur die Stimme aus `state/stimmprofil.json` (voice_id V0F28cOOP3tX9DJ9XoxM, Modell eleven_v4, eine Aufnahme `generations_count 1`). Bei Ausfall der Stimme oder des Modells: NICHT veröffentlichen, NICHT auf eine andere Stimme wechseln, Grund in `lauf-log/` eintragen, Lauf beenden.
- Pro Lauf höchstens eine Veröffentlichung. Ist heute (Europe/Berlin) schon eine Folge mit `datum` von heute und Status `oeffentlich` eingetragen: nichts tun.
- Jede Kernzahl der Folge hat eine Quelle (Link in `quellen`). Ohne belegbaren Fakt keine Folge.
- Nie eine Aufnahme zweimal erzeugen "zum Probieren" (jede kostet Credits). Nie einen Upload wiederholen, ohne vorher zu prüfen, ob die Folge schon online ist.
- Skript fürs Ohr: kein "Wusstest du schon", direkt beginnen, enden, wenn die Frage beantwortet ist; letzter Satz immer "Folge mir für mehr Zahlen, die man nicht fühlen kann." Zahlen im gesprochenen Text ausschreiben (viereinhalb, einundzwanzig), keine Abkürzungen. Gesprochen 62–85 Wörter (ergibt mit den Pausen 30–45 s).

## Schritte
1. **Start**: Repository klonen (add_repo ramhoof86-ai/zehnhoch-videos mit access push, klonen, register_repo_root). `state/modus.json` lesen: bei `"testlauf": true` nur die Zugriffe prüfen (Repo schreiben, ElevenLabs creative_get_available_assets, Windsor get_connectors, get_data) und in `lauf-log/` berichten, sonst nichts erzeugen.
2. **Offener Upload / bereite Folge**:
   - Eintrag mit Status `upload_gestartet` ohne `video_id`: mit Windsor get_data (connector youtube, account 160236, Felder video_title, privacy_status, videourl, published_at, date_preset last_30d) nach dem Titel suchen. Gefunden: ID eintragen, ggf. Sichtbarkeit korrigieren (siehe Schritt 10), Lauf beenden. Nicht gefunden: Eintrag auf `fehlgeschlagen` setzen und mit neuer Folge weitermachen.
   - Eintrag mit Status `bereit_privat` und `video_id`: Folge mit Windsor execute_action update_video_details (privacy_status public) veröffentlichen, Sichtbarkeit prüfen (Schritt 10), Status `oeffentlich`, `datum` heute, Lauf beenden.
3. **Thema**: aus `state/themen.json` ("vorgemerkt") das nächste Thema nehmen oder ein neues wählen, das nicht in `verbraucht` oder `folgen.json` steht. Konkrete Frage pro Folge. Das Thema vor der Produktion in `folgen.json` (Status `in_arbeit`) eintragen.
4. **Recherche** (WebSearch/WebFetch): für jede Zahl eine Primär-/Behördenquelle (USGS, NASA, ICS, Fachartikel mit DOI). Zahlen selbst nachrechnen (Python). Unklare oder strittige Werte weglassen oder als "rund" sprechen. Quellenlinks merken.
5. **Skript + Szenenbeschreibung**: 7–10 Sätze, 3–5 Szenen. `episodes/folge-NN.json` anlegen (Format wie `episodes/folge-02.json`): `sentences` mit `text` (genau der gesprochene Text, ohne Tags) und `sub` (Untertitel, höchstens 2 Zeilen mit `\n`), `scenes` mit `first` (Index des ersten Satzes der Szene) und Typ `counter`, `timeline`, `cards` oder `bars` (Parameter siehe `tools/render.py`). Letzte Szene `cards` mit `"brand": true`.
6. **Stimme**: `creative_create_flow` (Name = Folge). `creative_generate_speech` mit flow_id, model_id eleven_v4, voice_id aus dem Profil, generations_count 1 und Prompt = `[curious, lively] ` + gesprochener Text (nach der Frage eines Satzes ggf. ` [short pause] `). Danach `creative_get_flow_run_status` abfragen, bis fertig. Merken: Audio-`node_id`, `generation_id`, Wörterliste (nur `text` und `start`).
7. **Video** (der Download der Audiodatei ist aus der Sitzung gesperrt; deshalb wird im ElevenLabs-Flow gerendert): `creative_add_flow_node` mit node_type `sandbox`, model_id `eleven_sandbox`, `size: large`, `timeout_seconds: 180`, Label z. B. "Folge NN rendern". Eingaben (assets): `voice` = Audio (mit `creative_connect_flow_nodes`, target_port `voice`, Quelle = TTS-Knoten), Text-Eingaben mit `reference.inline_text`: `render_py` (Inhalt von `tools/render.py`, unverändert), `episode` (Inhalt von `episodes/folge-NN.json`), `words` (die Wörterliste als JSON `[{"text":..,"start":..}]`). Ausgabe `{"filename":"folge.mp4","content_schema":{"type":"video"}}`. Skript:
   `set -euo pipefail` / `python3 "$RENDER_PY_FILE" "$VOICE" "$WORDS_FILE" "$EPISODE_FILE" "$TMP/r" >&2` / `cp "$TMP/r/video.mp4" "$OUT/folge.mp4"`.
   Mit `creative_run_flow_nodes` starten, per `creative_get_flow_run_status` abwarten. Ergebnis: `content_url` des Videos (zeitlich begrenzt gültig, sofort hochladen) plus `duration_secs`, `width`, `height`.
8. **Prüfung** (alles muss bestehen, sonst Fehler beheben und neu rendern – höchstens 2 Wiederholungen des Renderns, die Aufnahme bleibt dieselbe, nur bei falschem gesprochenem Text eine neue Aufnahme):
   - Dauer 30–45 s, 1080×1920, Video- und Audiospur vorhanden.
   - Stimme: in der Generierung der Aufnahme steht die voice_id aus dem Profil.
   - Aussprache: `creative_transcribe_audio` (model eleven_scribe_v1) auf dem Audio-Knoten; Zahlen und Namen mit dem Skript vergleichen.
   - Verständlichkeit: Sätze kurz, Zahlen ausgeschrieben, Frage in den ersten 5 Sekunden, Antwort am Ende.
   - Untertitel: stammen aus den Wortzeiten (Beginn je Satz); zusätzlich ein Kontrollbogen: zweiten Sandbox-Knoten mit `clip` = Video bauen, der mit ffmpeg 12 Bilder zu einem Bild kachelt (Ausgabe .png), mit `creative_get_generations` ansehen: Text lesbar, nichts abgeschnitten, Untertitel nicht im unteren YouTube-Bereich (y > 1600), Inhalt passt zum Gesprochenen.
   - Fakten: jede Zahl im Video gegen die Quelle und die Rechnung aus Schritt 4.
9. **Upload** (vorher in `folgen.json` Status `upload_gestartet` mit Titel eintragen, committen und pushen): Windsor `execute_action` connector `youtube`, action `upload_video`, account `160236`, params: `video_url` = content_url, `title` (≤ 100 Zeichen, Frage oder Aussage, endet mit ` #Shorts`), `description` (Zusammenfassung, Rechnung, Quellenlinks, "Zehnhoch: Zahlen, die man nicht fühlen kann." und Hashtags), `tags`, `made_for_kids: false`, `privacy_status: public`. Nur ein Versuch; bei Fehler erst Schritt 2 (offener Upload) prüfen, dann höchstens ein zweiter Versuch.
10. **Sichtbarkeit prüfen**: Antwort des Uploads (steht dort "as public"?) und Windsor get_data (Felder video_title, privacy_status, videourl; Daten kommen aus dem Zwischenspeicher und können einige Zeit hinterherhinken). Zeigt es `private` oder `unlisted`: update_video_details (privacy_status public) und erneut prüfen. Ist das Video noch nicht in der Liste: Status `oeffentlich_ungeprueft` und beim nächsten Lauf in Schritt 2 nachprüfen.
11. **Speichern**: `state/folgen.json` (nr, thema, titel, status, video_id, link, datum, quellen), `state/themen.json` (Thema nach `verbraucht`), `episodes/folge-NN.json`, kurzer Bericht in `lauf-log/JJJJ-MM-TT.md`. Committen und pushen (`git -c push.negotiate=true push origin HEAD`); Commit-Nachrichten enden mit den Attributionszeilen aus dem System-Hinweis.
12. **Abschluss**: Kurzbericht an den Auftraggeber: Thema, Link, Sichtbarkeit, Credits (ca. 470 pro Folge), Auffälligkeiten.

## Kosten pro Folge (Stand 2026-12-06)
ElevenLabs: Sprachaufnahme ca. 440–470 Credits (ca. 9 US-Cent), Rendern im Flow (Sandbox) einige Credits, Transkription geringfügig. Windsor: Upload über den YouTube-Anschluss, Tageskontingent der YouTube-Schnittstelle (ein Upload kostet ca. 1600 von 10 000 Einheiten). GitHub: kostenlos.
