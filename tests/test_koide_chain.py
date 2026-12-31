"""Published prediction data and the browser's signed-root calculations."""
import json
from pathlib import Path
import shutil
import subprocess

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_published_prediction_inputs():
    site = json.loads((ROOT / "docs/data.json").read_text())
    supplement = yaml.safe_load((ROOT / "data/koide_supplement.yaml").read_text())
    # YAML year keys are integers. JSON object keys are always strings.
    for column in supplement["inputs"].values():
        column["editions"] = {str(y): row for y, row in column["editions"].items()}
    assert site["koide_supplement"] == supplement["inputs"]
    assert site["koide_benchmarks"] == yaml.safe_load(
        (ROOT / "data/koide_benchmarks.yaml").read_text())
    # Keep the CL and any secondary printed error component in the browser.
    editions = {}
    for q in site["quantities"]:
        if q["key"] not in {"s_quark_mass", "c_quark_mass", "b_quark_mass", "t_quark_mass", "b_over_s"}:
            continue
        for p in q["series"]["pdg_database"]:
            year = p["year"]
            if year not in editions:
                raw = yaml.safe_load((ROOT / f"data/{year}/summary.yaml").read_text())
                editions[year] = raw["quantities"]
            entry = editions[year][q["key"]]
            for key in ("value_text", "confidence_level", "unit", "limit_type"):
                assert p.get(key) == entry.get(key)


def test_signed_predictions():
    if not shutil.which("node"):
        pytest.skip("node not installed")
    subprocess.run(["node", ROOT / "tests/koide_chain.js"], check=True, timeout=30)
