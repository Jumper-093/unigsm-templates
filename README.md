# UniGSM-Vorlagen

Spiel-Vorlagen für [UniGSM](https://github.com/Jumper-093/unigsm), das Gameserver-Panel der Community „Das Unikat“. Jede Datei in `templates/` beschreibt ein Spiel: Installation, Start, Ports, Einstellungen (Deutsch und Englisch), Erkennung, sauberes Stoppen, Mods.

UniGSM holt die Vorlagen von hier (System → Spiel-Vorlagen). Neue Spiele und Korrekturen kommen so ohne Update des Panels. Laufende Server ändern sich nicht von selbst: Sie zeigen ein Vorlagen-Update mit Änderungsliste, das man pro Server übernimmt.

## Stand der Spiele

Siehe [SPIELE.md](SPIELE.md).

- **Stabil**: auf einem echten Server getestet und bestätigt
- **Test**: von Hand geprüft und angepasst, auf Windows noch nicht bestätigt
- **Neu**: automatisch aus AMP übernommen, Texte zunächst nur auf Englisch. Hinweise pro Spiel (was nicht übernommen werden konnte) stehen in [docs/UMWANDLUNG.md](docs/UMWANDLUNG.md). Diese Vorlagen brauchen UniGSM ab v0.45.0 (`minVersion`).

## Regeln für Änderungen

- Wer eine Vorlage ändert, zählt `version` hoch und trägt die Änderung in `changelog` ein (Deutsch und Englisch). Sonst sehen bestehende Server kein Update.
- Jeder sichtbare Text steht als `{"de": "…", "en": "…"}` da.
- Ein Spiel wird erst `stable`, wenn es auf dem Server bestätigt ist.
- Danach `python3 tools/liste.py` ausführen, damit SPIELE.md stimmt.

## Herkunft und Lizenz

Viele Vorlagen bauen auf [CubeCoders/AMPTemplates](https://github.com/CubeCoders/AMPTemplates) auf (MIT-Lizenz, Copyright CubeCoders Limited, siehe `THIRD_PARTY_AMPTemplates-LICENSE.txt`). Die Daten wurden in das UniGSM-Format übertragen, geprüft, ergänzt und übersetzt. Dieses Repo steht ebenfalls unter der MIT-Lizenz (`LICENSE`).

---

*English: Game server templates for UniGSM, partly based on CubeCoders/AMPTemplates (MIT). All texts are German and English. See SPIELE.md for the list of games.*
