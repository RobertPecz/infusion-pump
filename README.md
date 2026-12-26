# Infusion pump simulator

Szimulált infúziós pumpa Python- és pytest-gyakorláshoz. Nem orvosi eszköz.

## Indulás (Linux)

    cd infusion-pump
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    pytest

Ha a `venv` hiányzik: `sudo apt install python3-venv`.

A várt eredmény: 1 sikeres teszt.

## Első feladat

1. Olvasd el a `docs/requirements.md` fájlból a REQ-001, REQ-002 és REQ-003 sort.
2. Írj hozzájuk teszteket a `tests/test_pump.py` fájlba.
3. A kódban van hiba. Teszttel találd meg, és csak utána javítsd.
