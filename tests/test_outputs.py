import json
from pathlib import Path

REPORT = Path("/app/out.json")

def load_report():
    assert REPORT.exists(), "Expected /app/out.json to be created."
    return json.loads(REPORT.read_text())

def test_report_exists():
    """The agent produced a report file. task.toml file says to find "/app/out.json" """
    """save the report as /app/out.json."""
    assert REPORT.exists(), "Expected /app/out.json to be created."

def test_total_requests();
    """report the total number of requests"""
    report = load_report()
    assert report["total_requests"]  ==<EXPECTED_TOTAL_REQUESTS>

def test_unique_ips():
    """Report the number of unique ID addresses"""
    report = load_report()
    assert report["unique_ips"] == <EXPECTED_UNIQUE_IPS>

def test_top_path():
    """Report most frequently used path"""
    report = load_report()
    assert report["top_path"] == <EXPECTED_TOP_PATH>
