"""Text from a client file must not become a formula, whatever separator Excel uses to open the CSV."""
import csv
import io
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from grc_assistant import safecells  # noqa: E402

TRAPS = ["=1+1", "+1+1", "-1+1", "@SUM(1,1)"]


@pytest.mark.parametrize("written", [",", ";"])
@pytest.mark.parametrize("opened", [",", ";", "\t"])
@pytest.mark.parametrize("trap", TRAPS)
def test_no_cell_starts_like_a_formula(written, opened, trap):
    f = io.StringIO(newline="")
    w = safecells.writer(f, delimiter=written)
    for before in ("", "Backups?;", "Backups?,", "Backups?\t", "Backups?\n", "Backups?\r\n", "Backups?;;"):
        w.writerow(["Q1", before + trap + ";thanks", "Yes"])
        w.writerow([before + trap, "Yes"])
    cells = [c for row in csv.reader(io.StringIO(f.getvalue(), newline=""), delimiter=opened) for c in row]
    assert cells and not [c for c in cells if c[:1] in ("=", "+", "-", "@")]


@pytest.mark.parametrize("value", ["Yes; MFA, backups", "a-b; c=d", "-", "", 5, -5, None])
def test_normal_values_are_unchanged(value):
    assert safecells.safe(value) == value
