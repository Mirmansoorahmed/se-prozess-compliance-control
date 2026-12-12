"""Demo runner: HTML report builds from real-shaped results."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "run_demo", ROOT / "demo" / "run_demo.py")
run_demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run_demo)


def _quant():
    return {
        "order_count": 2, "open_count": 1,
        "findings": [{
            "se_auftrag": "SE-1", "application": "App",
            "bearbeiter": "Anna", "expected": "closed in 3 months",
            "actual": "still open", "severity": "high",
            "aging_bucket": "3-6", "type": "quantitative",
        }],
    }


def test_build_report_counts_and_honesty(tmp_path, monkeypatch):
    monkeypatch.setattr(run_demo, "OUT", tmp_path)
    qual = {"open_count": 2, "findings": _quant()["findings"] + [{
        "se_auftrag": "SE-2", "expected": "sections present",
        "actual": "Sicherheit missing", "note": "human review",
        "type": "qualitative",
    }]}
    workflow = {"waves": [{
        "wave": "final", "at": "2027-01-01",
        "counts": {"ABGESCHLOSSEN": 88, "ESKALIERT": 12},
        "note": "done",
    }]}
    report = run_demo.build_report(_quant(), qual, workflow)
    text = report.read_text(encoding="utf-8")
    assert "88" in text and "12" in text
    assert "Synthetische" in text
    assert "nicht</strong> in" in text  # rulebook honesty
    assert "SE-1" in text and "SE-2" in text


def test_demo_scripts_exist():
    for name in ("run-demo.bat", "run-demo.ps1", "run-demo.sh",
                 "run_demo.py"):
        assert (ROOT / "demo" / name).is_file(), name
