"""Generate a full-continuum grid by equidistributing E^(-7/20)."""

import argparse
import json
from decimal import Decimal, localcontext
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without Python optimization (-O or -OO).")


GRIDS = {
    "submission": ([1550, 1682, 1698, 1700], 417),
    "min-energy": ([1550, 1650, 1690, 1699, 1700], 406),
    "scout": ([1550, 1650, 1690, 1699, 1700], 512),
}


def energy_grid(count):
    with localcontext() as context:
        context.prec = 60
        power = Decimal("-0.35")
        start = Decimal(49_000)**power
        step = (Decimal(10_000_000)**power - start) / count
        return [round((start + index * step)**(1 / power)) for index in range(count + 1)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", choices=GRIDS, default="submission")
    options = parser.parse_args()
    indices, count = GRIDS[options.grid]
    certificate = {"index_ticks": indices, "energy_ticks": energy_grid(count)}
    directory = Path(__file__).resolve().parent / options.grid
    directory.mkdir(exist_ok=True)
    (directory / "certificate.json").write_text(json.dumps(certificate) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
