import json
from pathlib import Path


def test_report_exists_and_is_valid_json():
    """
    Verifies instruction.md success criterion:
    The agent must produce a JSON summary report file.
    """
    output_file = Path("/app/out.json")

    assert output_file.exists(), "no out.json found"

    with output_file.open() as f:
        report = json.load(f)

    assert isinstance(report, dict), "report must be a JSON object"


def test_report_contains_correct_summary_values():
    """
    Verifies instruction.md success criterion:
    The report must contain the correct parsed summary:
    total requests, unique IP count, and top requested path.
    """
    output_file = Path("/app/out.json")

    with output_file.open() as f:
        report = json.load(f)

    assert report["total_requests"] == 5
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"