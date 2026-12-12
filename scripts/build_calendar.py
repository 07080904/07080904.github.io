#!/usr/bin/env python3
"""Calcola i turni del mese corrente e del successivo -> _data/turni.json.

Rotazione (ricavata dai turni cartacei): ogni domenica ognuno scala di un posto
(cucina -> riposo -> bagno -> cucina ...), cioe' il numero del coinquilino per
ogni ruolo diminuisce di 1 (modulo 3). Solo standard library.
Per provare: OGGI=2026-10-15 python3 scripts/build_calendar.py
"""
import calendar, json, os, re, sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
MESI = ["Gennaio", "Febbraio", "Marzo", "Aprile", "Maggio", "Giugno", "Luglio",
        "Agosto", "Settembre", "Ottobre", "Novembre", "Dicembre"]


def leggi_config():
    cfg = {}
    for riga in (ROOT / "coinquilini.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^([a-z0-9_]+):\s*(.+?)\s*$", riga)
        if m:
            cfg[m.group(1)] = m.group(2)
    return cfg


def parse_data(s):
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    sys.exit(f"coinquilini.md: data non valida: {s!r}")


def main():
    cfg = leggi_config()
    nomi = {i: cfg.get(f"coinquilino{i}") for i in (1, 2, 3)}
    if not all(nomi.values()):
        sys.exit("coinquilini.md: servono coinquilino1, coinquilino2, coinquilino3")

    ancora = parse_data(cfg.get("data", ""))
    if ancora.weekday() != 6:
        sys.exit(f"coinquilini.md: {ancora} non e' una domenica")
    base = {r: int(cfg.get(r, 0)) for r in ("cucina", "bagno", "riposo")}
    if sorted(base.values()) != [1, 2, 3]:
        sys.exit("coinquilini.md: cucina, bagno e riposo devono essere 1, 2 e 3 (tutti diversi)")

    def turno(domenica):
        w = (domenica - ancora).days // 7  # settimane dal primo turno (anche negative)
        out = {}
        for r, n in base.items():
            k = (n - 1 - w) % 3 + 1
            out[r] = nomi[k]
            out[r + "_n"] = k  # numero del coinquilino: serve per il colore
        return out

    oggi = (date.fromisoformat(os.environ["OGGI"]) if os.environ.get("OGGI")
            else datetime.now(ZoneInfo("Europe/Rome")).date())

    def mese(anno, m):
        domeniche = [d for d in calendar.Calendar().itermonthdates(anno, m)
                     if d.month == m and d.weekday() == 6]
        return {
            "nome": MESI[m - 1],
            "titolo": f"{MESI[m - 1]} {anno}",
            "turni": [{"data": d.strftime("%d/%m"), **turno(d)} for d in domeniche],
        }

    a2, m2 = (oggi.year + 1, 1) if oggi.month == 12 else (oggi.year, oggi.month + 1)
    out = {
        "generato": oggi.strftime("%d/%m/%Y"),
        "anno": oggi.year,
        "nomi": [nomi[1], nomi[2], nomi[3]],
        "corrente": mese(oggi.year, oggi.month),
        "prossimo": mese(a2, m2),
    }
    (ROOT / "_data").mkdir(exist_ok=True)
    (ROOT / "_data" / "turni.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
