import json
import re
from collections import Counter
from pathlib import Path


def expected_report():
    paths = Counter()
    ips = set()
    total = 0

    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            ips.add(line.split()[0])

            m = re.search(
                r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ',
                line,
            )

            if m:
                paths[m.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load_report():
    report = Path("/app/report.json")
    assert report.exists(), "report.json was not created"
    return json.loads(report.read_text())


def test_success_criterion_2_report_exists():
    """Success criterion 2: report is written to /app/report.json."""
    assert Path("/app/report.json").exists()


def test_success_criteria_3_to_6_report_values():
    """Success criteria 3-6: verify the generated summary values."""
    assert load_report() == expected_report()