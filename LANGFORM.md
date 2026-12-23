**AUSGESETZT seit 2026-12-23 (Auftraggeber im Chat): keine Langvideos, bis der Stil auf das Bildsystem 2.0 (PRODUKTION.md) umgestellt ist.**

# Zehnhoch Langformat (ab 2026-12-09), jeden Freitag ein Langvideo statt eines Shorts

Ziel: öffentliche Sehstunden für das YPP (Shorts-Feed-Stunden zählen nicht, siehe WACHSTUM.md) und Abonnenten.
Ab 2026-12-12 veröffentlicht der Lauf Langvideos wie die Shorts selbst (Upload privat mit `publish_at` 17:00 Uhr, siehe PRODUKTION.md).

## Maskottchen
Okto, ein vereinfacht-realistischer Oktopus (Farbverlauf Violett bis Koralle, waagerechte Pupillen, Saugnäpfe), die "10" leuchtet als Punktmuster auf dem Mantel (eigene Figur, per Code gezeichnet: `tools/maskottchen.py`, Stimmungen calm, alert, focus). Er führt durch das Video und erscheint kurz am Ende der Shorts (Karte mit Okto statt nur Schrift, ab Folge 4 optional).

## Format
- 16:9, 1920x1080, 6 bis 8 Minuten gesprochen (ca. 900 bis 1.100 Wörter), gleiche Stimme laut state/stimmprofil.json, Modell eleven_v4.
- Aufbau: Hook (erste 10 s: überraschende Zahl, Okto reagiert), 4 bis 6 Kapitel (je eine Größenordnung oder ein Vergleich, jeweils eigene Animation und Quelle), Rückblick, Frage an die Zuschauer. Kapitelmarken in der Beschreibung (00:00 ...), damit YouTube Kapitel anzeigt.
- Pro Kapitel Animationstypen wechseln (counter, timeline, bars, cards, plus neue: Skala/Zoom mit Zehnerpotenzen), keine reine Textfolie.
- Kosten: ca. 1 Credit je Zeichen Sprechtext, also ca. 6.000 bis 8.000 Credits je Langvideo (Starter-Tarif: 40.000 Credits im Monat). Vor der Aufnahme Kosten schätzen (estimate_only).
- Titel: Zahl/Gegensatz zuerst, ohne #Shorts. Vorschaubild (Thumbnail) lässt sich per Windsor nicht setzen: der Auftraggeber lädt es im Studio hoch; der Lauf legt das Bild als Datei in das Repository (`videos/`).

## Erstes Thema (Vorschlag)
"Zehnhoch: eine Reise durch 27 Zehnerpotenzen" (vom Atomkern bis zum sichtbaren Universum), Kapitel: 10^-15 Atomkern, 10^-10 Atom, 10^-6 Zelle, 10^0 Mensch, 10^7 Erde, 10^11 Sonnensystem, 10^21 Milchstraße, 10^26 sichtbares Universum. Jede Größe vor der Produktion mit Primärquelle belegen.

## Technik (Stand 2026-12-09)
- Okto: `tools/maskottchen.py` (vom Auftraggeber freigegeben). Renderer: `tools/render_long.py` (getestet mit Testton, 1920x1080, 24 fps, Szenen hook, scale, counter, bars, cards, outro, Okto-Stimmungen calm/alert/focus pro Szene oder Satz).
- Episodenformat wie bei den Shorts (`sentences` mit `text`, `sub`, optional `mood`; `scenes` mit `first`, `type`, `chapter`). Exponenten in Texten als Unicode (10⁻¹⁵ m), im Typ `scale` und `hook` zeichnet der Renderer sie selbst.
- Renderzeit (Test, 2 Kerne): ca. 0,75 s je Videosekunde. Im ElevenLabs-Flow ist die Laufzeit je Sandbox-Knoten auf 180 s begrenzt, deshalb das Video in Teilen rendern: `--from SEK --to SEK` (ca. 150 s Video je Lauf, size large, Workers 4), danach die Teile mit `ffmpeg -f concat -c copy` in einem eigenen Knoten verbinden. Ton, Wortzeiten und Episodendatei sind in jedem Teil dieselben.
- Sprechtext Langformat: Zahlen ausgeschrieben (wie bei den Shorts), 900 bis 1.100 Wörter, Wortzahl je Satz muss mit `text` übereinstimmen.

## Wochenlauf (Freitag, eigene geplante Aufgabe "Zehnhoch Wochenvideo", Start 10:07 Uhr Europe/Berlin)
Der Tageslauf (16:28 Uhr) läuft Samstag bis Donnerstag; am Freitag macht NUR der Wochenlauf ein Video, und zwar das lange. Auftraggeber (2026-12-09): "jeden Freitag das lange Video statt eines Shorts". Auch hier gilt: privat hochladen bis spätestens 16:50 Uhr, nie selbst veröffentlichen, Freigabe durch den Auftraggeber für 17:00 Uhr.
1. Repository bereitstellen (wie PRODUKTION.md Schritt 1), `state/modus.json` lesen, `WACHSTUM.md` und diese Datei lesen. Offene Einträge (`upload_gestartet`, `bereit_privat`) wie PRODUKTION.md Schritt 2 behandeln. Liegt für diese Woche schon ein Langvideo (Status in `state/folgen.json` mit `"format": "lang"` und Datum dieser Woche), nichts tun.
2. **Credits prüfen (Regel des Auftraggebers, 2026-12-09: der tägliche Short hat Vorrang)**: `account_get_usage` abrufen; verbleibend = `character_limit` minus `character_count`; Rücksetzzeit = `next_character_count_reset_unix` (in Europe/Berlin umrechnen). Reserve für die Shorts = 560 Credits mal Anzahl der Tage von morgen bis einschließlich dem Tag vor dem Rücksetzen (alle Tage zählen, auch Freitage) plus 1.000. Kosten Langvideo = Zeichenzahl des Sprechtexts (ca. 5.000 bei 5 bis 6 Minuten) plus 500 für Probenläufe.
   - Langvideo nur, wenn verbleibend minus Kosten Langvideo größer oder gleich der Reserve ist.
   - Sonst **kein Langvideo** (bis zum Rücksetzen pausiert; danach läuft die Rechnung von selbst wieder an und das Langvideo kommt zurück, sobald es sich wieder ausgeht). Stattdessen macht dieser Freitagslauf den normalen Short nach PRODUKTION.md (Thema aus `state/themen.json`, privat bis 16:50, Freigabe durch den Auftraggeber) und meldet per PushNotification, dass das Langvideo wegen der Credits pausiert.
   - Rechnung und Ergebnis (verbleibend, Reserve, Kosten, Entscheidung) in `lauf-log/` festhalten.
3. Thema: das nächste unverbrauchte aus `state/langthemen.json`. Jede Zahl mit Primärquelle (WebSearch/WebFetch), nachrechnen, Quellen in `quellen`.
4. Skript und Szenen: `episodes/lang-NN.json` (Format siehe Technik), 4 bis 5 Kapitel mit `chapter`, Hook in den ersten 10 s, Okto-Stimmungen, Abspann mit `question`. Eintrag in `state/folgen.json` mit Status `in_arbeit`, `"format": "lang"`.
5. **Stimme**: Sprechtext in Teile von höchstens 2.500 Zeichen (an Kapitelgrenzen) teilen, je Teil `creative_generate_speech` (voice_id und eleven_v4 laut Stimmprofil, `generations_count` 1, Prompt `[curious, lively] ` + Text), Status abwarten, Wörterliste (`text`, `start`) und Dauer je Teil merken. Danach in einem Sandbox-Lauf die Teile mit je 0,35 s Pause zu einer Datei verbinden (ffmpeg) und die Wortzeiten der späteren Teile um die Länge der früheren Teile plus Pausen verschieben. Transkription (`creative_transcribe_audio`) prüft Zahlen und Namen. Nie eine Aufnahme zum Probieren wiederholen.
6. **Rendern** in Teilen: `tools/render_long.py` und `tools/maskottchen.py` sowie `episodes/lang-NN.json` und die Wörterliste als Text-Knoten im Flow ablegen (`creative_add_flow_asset_node`, modality text, `inline_text`) und dem Lauf als `inputs` übergeben (Dateinamen `render_long.py`, `maskottchen.py`, `episode.json`, `words.json`, `voice.mp3`); ein Befehl von höchstens 30.000 Zeichen reicht nicht für alles inline. Je Lauf (`creative_execute_sandbox`, size large) `python3 render_long.py voice.mp3 words.json episode.json "$TMP/r" --workers 4 --from A --to B` mit ca. 150 s Video pro Teil, dann die Teile mit `ffmpeg -f concat -c copy` verbinden. Für die Upload-Adresse das fertige Video als Eingang in einen Durchreich-Knoten (`cp "$CLIP" "$OUT/lang.mp4"`) legen und diesen Knoten im Flow starten: erst dann gibt es eine `content_url`. Dieser Weg ist noch NICHT im Betrieb getestet: scheitert er, Fehler in `lauf-log/` festhalten und melden, nicht improvisieren.
7. Prüfung: Dauer 4 bis 8 Minuten, 1920x1080, Bild und Ton, Kontaktbogen und Kapitelmarken ansehen/prüfen (`bericht.json`), Zahlen gegen Quellen.
8. Upload wie PRODUKTION.md Schritt 9 bis 12 mit `privacy_status private` und `publish_at` 17:00 Uhr, Titel ohne `#Shorts`, Beschreibung mit Kapitelmarken (`00:00 …`), Quellen, Rechnung, Kommentarfrage und am Ende dem Affiliate-Block (Vorlage in PRODUKTION.md, Tracking-ID `phinuatray-21`). Status `eingeplant`, Dateien und Log pushen, PushNotification (Thema, Link, "erscheint um 17:00 Uhr", Hinweis: Vorschaubild im Studio hochladen, Datei liegt unter `videos/`).

## Offen
- Vorschaubild (Thumbnail) als Datei bereitstellen (`videos/lang-NN-thumbnail.png`, 1280x720, mit Okto); der Auftraggeber lädt es im Studio hoch.
- Erster Wochenlauf: Freitag 2026-12-11.
