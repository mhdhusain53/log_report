from pathlib import Path
import json

def test_report_exists_and_format():
    """Verifies Success Criterion 1: The file /app/report.json must exist and be valid JSON."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    
    try:
        with open(report_path, "r") as f:
            json.load(f)
    except json.JSONDecodeError:
        assert False, "report.json is not valid JSON"

def test_total_requests():
    """Verifies Success Criterion 2: 'total_requests' must equal the total number of log entries parsed."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"Expected 6 total requests, got {data.get('total_requests')}"

def test_unique_ips():
    """Verifies Success Criterion 3: 'unique_ips' must capture the accurate count of unique client IP addresses."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"

def test_top_path():
    """Verifies Success Criterion 4: 'top_path' must identify the most frequently requested HTTP path."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"Expected top path to be '/index.html', got {data.get('top_path')}"
