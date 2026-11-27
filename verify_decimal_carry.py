"""Original synthetic decimal conversion reference; not application source."""
import csv
import re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

def convert(value):
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,6})?", value):
        raise ValueError("Use a nonnegative decimal duration with up to six places")
    total = int((Decimal(value) * 60).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    hours, minutes = divmod(total, 60)
    return total, hours, minutes

def verify():
    rows = list(csv.DictReader(Path(__file__).with_name("decimal-carry-fixtures.csv").open()))
    for r in rows:
        result = convert(r["decimal_hours_input"])
        expected = tuple(int(r[k]) for k in ["expected_total_minutes", "expected_hours", "expected_minutes"])
        assert result == expected, r["case_id"]
        assert 0 <= result[2] < 60
    assert (7 * 60 + 45) - convert("7.45")[0] == 18
    assert 3 * 20 == 60 and convert(str(Decimal("0.33") * 3))[0] == 59
    for value in ["-1", "7:45", "", "NaN", "1.1234567"]:
        try:
            convert(value)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid decimal input accepted")
    print(f"{len(rows)} fixtures, notation difference, rounding sum and five invalid-input checks passed")

if __name__ == "__main__":
    verify()
