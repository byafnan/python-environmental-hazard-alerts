import pytest

from conftest import run_notebook

TSUNAMI = "tsunami_alert.ipynb"
AIR = "air_quality_recorder.ipynb"


def test_small_wave():
    out = run_notebook(TSUNAMI, ["0.5"])
    assert "Keep on monitoring" in out
    assert "region" not in out


@pytest.mark.parametrize("height, region, alert, action", [
    ("1", "Asia", "The tsunami is strong", "Send a research team"),
    ("7.9", "Africa", "The tsunami is strong", "Keep on monitoring"),
    ("8", "asia", "The tsunami is destructive", "Send a rescue team"),
    ("12", "Africa", "The tsunami is destructive", "Keep on monitoring"),
])
def test_tsunami(height, region, alert, action):
    out = run_notebook(TSUNAMI, [height, region])
    assert alert in out
    assert action in out


def statuses(out):
    return [l.split(" - ")[1] for l in out.splitlines() if l.startswith("Day ") and " - " in l]


@pytest.mark.parametrize("month, extra, count", [
    ("April", [], 30), ("June", [], 30), ("September", [], 30), ("November", [], 30),
    ("February", ["Y"], 29), ("February", ["N"], 28),
    ("January", [], 31), ("march", [], 31),
])
def test_reading_count(month, extra, count):
    out = run_notebook(AIR, [month, *extra] + ["10"] * count)
    assert len(statuses(out)) == count


def test_bands_and_edges():
    values = ["0", "50", "51", "100", "101", "200", "201", "300", "301"]
    out = run_notebook(AIR, ["February", "N"] + values + ["10"] * (28 - len(values)))
    assert statuses(out)[:9] == ["Good", "Good", "Moderate", "Moderate", "Unhealthy", "Unhealthy",
                                 "Very Unhealthy", "Very Unhealthy", "Hazardous"]


def test_negative_rejected():
    out = run_notebook(AIR, ["February", "N", "-5", "40"] + ["10"] * 27)
    assert out.count("API cannot be negative.") == 1
    assert statuses(out)[0] == "Good"
