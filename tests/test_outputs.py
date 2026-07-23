import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Computed by hand from environment/access.log (shipped as a fixed fixture):
#   6 request lines, 3 distinct client IPs, /index.html requested 3 times
#   (vs. 2 for /about.html and 1 for /api/login).
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_is_valid_json():
    """instruction.md criterion 1: /app/report.json exists and is valid JSON."""
    _load_report()


def test_total_requests():
    """instruction.md criterion 2: total_requests matches the log's request count."""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS


def test_unique_ips():
    """instruction.md criterion 3: unique_ips matches the log's distinct client count."""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS


def test_top_path():
    """instruction.md criterion 4: top_path matches the log's most-requested path."""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH
