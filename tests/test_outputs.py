"""Verifier for dynamo/log-report.

Copied to /tests/test_outputs.py and run by /tests/test.sh (plain pytest) after
the agent finishes. There is exactly one test per success criterion in
instruction.md; each test's docstring names the criterion it verifies. The tests
check the real contents of /app/report.json, not merely that the file exists.

Ground truth derived from environment/access.log (6 non-empty lines):
    total_requests = 6
    unique_ips     = 3            (192.168.0.1, 192.168.0.2, 10.0.0.5)
    top_path       = /index.html  (3 hits; /about.html 2, /api/login 1)
"""

import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")


def load_report():
    """Read and parse /app/report.json (test infrastructure, not a check)."""
    return json.loads(REPORT_PATH.read_text())


def test_report_exists_and_is_json_object():
    """Criterion 1: /app/report.json exists and is a single valid JSON object."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"
    try:
        report = json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        pytest.fail(f"/app/report.json is not valid JSON: {exc}")
    assert isinstance(report, dict), "/app/report.json must contain a JSON object"


def test_report_has_exact_keys():
    """Criterion 2: object has exactly total_requests, unique_ips, top_path."""
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"expected exactly those 3 keys, got {sorted(report)}"
    )


def test_total_requests_value():
    """Criterion 3: total_requests equals the number of request lines (6)."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips_value():
    """Criterion 4: unique_ips equals the number of distinct client IPs (3)."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path_value():
    """Criterion 5: top_path is the most frequently requested path (/index.html)."""
    report = load_report()
    assert report["top_path"] == "/index.html"


def test_field_types():
    """Criterion 6: total_requests & unique_ips are ints; top_path is a str."""
    report = load_report()
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["top_path"], str)
