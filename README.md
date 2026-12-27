# Den hrdinů Příbor 2027

Pracovní prezentace projektu POKOS v praxi Příbor 2027 a Kiss HomeStation.

## Spuštění webu

```bash
python3 -m http.server 4173
```

Otevřít `http://localhost:4173`.

## Agentní síť

Lokální orchestrace je dostupná bez externích služeb a generuje pouze kontrolní stav:

```bash
python3 agents/run.py
```

Výstup je uložený do `agents/output/network_status.json`.

Síť má role pro koordinaci, výzkum, vzdělávací návrh, bezpečnost, partnerství, evaluaci a komunikaci.
Ve výchozím režimu je konzultativní a před externím publikováním či závazkem vždy vyžaduje schválení člověkem.