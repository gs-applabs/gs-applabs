"""Select profile artwork using the Athens calendar; never alter other README lines."""
from datetime import date, timedelta, datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]
PATTERN = r'assets/(?:banner|seasonal/(?:christmas|easter|summer))-{mode}\.svg'

def easter(y):
    # Julian computus, Gregorian conversion valid 1900–2099.
    if not 1900 <= y <= 2099:
        raise ValueError("Outside supported calendar range")
    a, b, c = y % 4, y % 7, y % 19
    d = (19 * c + 15) % 30
    e = (2 * a + 4 * b - d + 34) % 7
    n = d + e + 114
    return date(y, n // 31, n % 31 + 1) + timedelta(days=13)

def season(today):
    if today.month == 12 or (today.month == 1 and today.day <= 6):
        return "christmas"
    if abs((today - easter(today.year)).days) <= 7:
        return "easter"
    if today.month in (6, 7, 8):
        return "summer"
    return "standard"

def render(original, today, root=ROOT):
    selected = season(today)
    base = "assets/banner" if selected == "standard" else "assets/seasonal/" + selected
    head, sep, rest = original.partition("\n")
    if not sep or "<picture>" not in head:
        raise RuntimeError("Expected first-line adaptive banner")
    for mode, expected in (("dark", 1), ("light", 2)):
        target = base + "-" + mode + ".svg"
        if not (root / target).is_file():
            raise FileNotFoundError(target)
        head, count = re.subn(PATTERN.format(mode=mode), target, head)
        if count != expected:
            raise RuntimeError(f"Expected {expected} {mode} references, found {count}")
    return head + sep + rest

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--date", type=date.fromisoformat, help="Override Athens date for reproducible checks")
    parser.add_argument("--check", action="store_true", help="Fail if banner is stale without editing")
    args = parser.parse_args()
    today = args.date or datetime.now(ZoneInfo("Europe/Athens")).date()
    path = ROOT / "README.md"
    original = path.read_bytes().decode("utf-8")
    updated = render(original, today)
    if original != updated:
        if args.check:
            raise SystemExit("Seasonal banner is stale")
        path.write_bytes(updated.encode("utf-8"))
    print(season(today), today)

if __name__ == "__main__":
    main()
