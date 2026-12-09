# Zehnhoch Langformat (ab 2026-12-09), 1 Video pro Woche

Ziel: öffentliche Sehstunden für das YPP (Shorts-Feed-Stunden zählen nicht, siehe WACHSTUM.md) und Abonnenten.
Der Auftraggeber gibt jedes Langvideo wie die Shorts selbst frei (Lauf lädt privat hoch, veröffentlicht nie selbst).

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

## Offen
- Wöchentliche Aufgabe (Zeitplan) und erste Produktion: erst nach Freigabe der Credit-Kosten (ca. 6.000 bis 8.000) und des Themas durch den Auftraggeber.
- Thumbnail als Datei bereitstellen (Auftraggeber lädt es im Studio hoch).
