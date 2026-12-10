# unigsm-templates: Notizen für Claude

- Vorlagen-Repo für UniGSM (Panel-Repo: Jumper-093/unigsm, dort CLAUDE.md und docs/TAGEBUCH.md mit allen Vorlagen-Feldern).
- Das Panel klont dieses Repo nach `<UniGSM>\templates-repo` und liest `templates/*.json`. Doppelte IDs: höhere `version` gilt (gleich = dieses Repo). Die Kopien in `unigsm/templates/` sind nur noch der Rückfall.
- Regeln: Bei jeder Änderung `version` hochzählen und `changelog` (de/en) ergänzen; alle Texte de/en; `stable` nur nach Bestätigung durch den Besitzer; danach `python3 tools/liste.py`.
- Vor dem Push prüfen: im UniGSM-Repo `node scratch/validate.mjs` bzw. `validateTemplate` aus `agent/dist/templates.js` über alle Dateien laufen lassen.
- Commit-Nachrichten auf Deutsch und verständlich (erscheinen im Panel als Änderungsliste). Kommunikation mit dem Besitzer auf Deutsch, ohne Gedankenstriche.
- Quelle für neue Spiele: CubeCoders/AMPTemplates (MIT), Lizenzhinweis in THIRD_PARTY_AMPTemplates-LICENSE.txt behalten.
