#!/usr/bin/env python3
"""Schreibt SPIELE.md aus templates/*.json (Aufruf: python3 tools/liste.py)."""
import json, os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ST = {'stable': 'Stabil', 'test': 'Test', 'new': 'Neu (automatisch übernommen)'}
rows = []
for f in sorted(os.listdir(os.path.join(root, 'templates'))):
    if not f.endswith('.json'): continue
    t = json.load(open(os.path.join(root, 'templates', f), encoding='utf-8'))
    rows.append((t.get('status', 'test'), t['name'], t['id'], t.get('version', 1), ', '.join(t.get('os', []))))
order = {'stable': 0, 'test': 1, 'new': 2}
rows.sort(key=lambda r: (order.get(r[0], 9), r[1].lower()))
with open(os.path.join(root, 'SPIELE.md'), 'w', encoding='utf-8') as out:
    out.write('# Spiele\n\nDiese Liste wird mit `python3 tools/liste.py` erzeugt, nicht von Hand ändern.\n\n')
    out.write(f'{len(rows)} Vorlagen, davon {sum(r[0]=="stable" for r in rows)} stabil.\n\n')
    out.write('| Spiel | Stand | ID | Version | System |\n|---|---|---|---|---|\n')
    for st, name, id_, ver, os_ in rows:
        out.write(f'| {name} | {ST.get(st, st)} | `{id_}` | {ver} | {os_.replace("win32", "Windows").replace("linux", "Linux")} |\n')
print(len(rows), 'Vorlagen')
