# Testlauf 2026-12-06 (Europe/Berlin 11:12, zweiter Lauf, vom Auftraggeber ausgelöst)

Modus: `testlauf: true`, `start_ab: 2026-12-07`. Es wurde nichts erzeugt, veröffentlicht oder bezahlt. (Stand zu Laufbeginn)

| Punkt | Ergebnis |
|---|---|
| Repository klonen / schreiben / pushen | ok (dieser Bericht) |
| Uhrzeit Europe/Berlin | ok: Sonntag 2026-12-06, 11:12 |
| ElevenLabs `creative_get_available_assets` | ok (kontaktbogen-folge-02.png, folge-02.mp4) |
| Windsor `get_connectors` | ok (youtube, Konto 160236) |
| Windsor `get_data` (video_title, privacy_status, videourl) | ok: Folge 1 d8yr5AZW0Y8 = public; Folge 2 ZO2khZaibH4 = private |
| WebSearch | ok (Standardsuche liefert Treffer) |
| Bash mit python3 | ok (Python 3.13.18) |
| Bash mit ffmpeg | ok (ffmpeg 6.1.1) |

Hinweise:
- `add_repo` / `register_repo_root` standen in dieser Sitzung nicht zur Verfügung; das Repository war bereits geklont. Kein Hindernis.
- Beim Push war `state/modus.json` im Repository bereits auf Betrieb ab 2026-12-07 freigegeben (Commit 042a2fa); dieser Lauf war davor gestartet.
