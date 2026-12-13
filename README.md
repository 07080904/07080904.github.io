# Turni coinquilini

Sito statico (Jekyll + GitHub Pages) con i turni della domenica: cucina, bagno, riposo.

- **Nomi e primo turno:** `coinquilini.md` (l'unico file da modificare).
- **Calcolo:** `scripts/build_calendar.py` gira nella GitHub Action prima di Jekyll e scrive `_data/turni.json` (mese corrente e successivo). La rotazione è: ogni domenica ognuno scala di un posto (cucina → riposo → bagno → cucina).
- **Build automatica:** ogni giovedì 05:00 UTC e il 1° del mese (`.github/workflows/pages.yml`). Impostare Settings → Pages → Source = GitHub Actions.
- **Colori:** `assets/css/style.css` (`.p1`, `.p2`, `.p3` = coinquilino 1 giallo ambra, 2 rosso, 3 verde; `.riposo` = grigio).

## Anteprima locale (dati fittizi)

```
docker compose up --build
```

Apre http://localhost:4000 con i dati di `fittizio.md` (caricati da `scripts/fittizio.rb`). `fittizio.md` e `scripts/fittizio.rb` sono usati solo da `docker-compose.yml`: la build su GitHub non li legge e non li pubblica. Dopo aver modificato `fittizio.md` riavvia il container.
 
