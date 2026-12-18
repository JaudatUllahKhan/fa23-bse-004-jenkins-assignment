import os
import json
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

tests = []
xml_file = Path("pytest-results.xml")

if xml_file.exists():
    root = ET.parse(xml_file).getroot()

    for case in root.iter("testcase"):
        problem = case.find("failure")
        if problem is None:
            problem = case.find("error")

        skipped = case.find("skipped")

        if problem is not None:
            result = "failed"
            message = problem.get("message")
        elif skipped is not None:
            result = "skipped"
            message = skipped.get("message")
        else:
            result = "passed"
            message = None

        tests.append({
            "name": case.get("name"),
            "result": result,
            "failure_message": message
        })

passed = sum(t["result"] == "passed" for t in tests)
failed = sum(t["result"] == "failed" for t in tests)
skipped = sum(t["result"] == "skipped" for t in tests)

exit_code = int(os.getenv("TEST_EXIT_CODE", "0"))

report = {
    "repository": "JaudatUllahKhan/fa23-bse-004-jenkins-assignment",
    "branch": os.getenv("GIT_BRANCH", "main"),
    "commit_sha": os.getenv("GIT_COMMIT", "local"),
    "run_id": os.getenv("BUILD_NUMBER", "local"),
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "tests": tests,
    "total": len(tests),
    "passed": passed,
    "failed": failed,
    "skipped": skipped,
    "status": "passed" if failed == 0 and passed > 0 and exit_code == 0 else "failed"
}

with open("test-report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print(json.dumps(report, indent=4))
