import json
import subprocess
import sys
from pathlib import Path

MARKERS = ["api", "service", "database", "alembic"]
REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)


def run_marker(marker: str) -> dict:
    report_file = REPORT_DIR / f"{marker}.json"
    report_file.unlink(missing_ok=True)

    cmd = [
        sys.executable,
        "-m",
        "pytest",
        "-m",
        marker,
        "--json-report",
        f"--json-report-file={report_file}",
        "-q",
    ]
    if marker == "alembic":
        cmd.append("--test-alembic")

    proc = subprocess.run(cmd)

    if report_file.exists():
        data = json.loads(report_file.read_text(encoding="utf-8"))
        summary = data.get("summary", {})
        summary.setdefault("exit_code", proc.returncode)
        return summary

    return {"total": 0, "exit_code": proc.returncode}


def main() -> int:
    per_marker: dict[str, dict] = {}

    for marker in MARKERS:
        print(f"\n{'=' * 60}")
        print(f"МАРКЕР: {marker}")
        print("=" * 60)
        per_marker[marker] = run_marker(marker)

    keys = ("passed", "failed", "skipped", "error", "total")
    totals = {k: sum(m.get(k, 0) for m in per_marker.values()) for k in keys}

    print("\n" + "=" * 60)
    print("ПОМОДУЛЬНАЯ СТАТИСТИКА")
    print("=" * 60)
    for marker, stats in per_marker.items():
        print(
            f"{marker:10}  "
            f"passed={stats.get('passed', 0):>3}  "
            f"failed={stats.get('failed', 0):>3}  "
            f"skipped={stats.get('skipped', 0):>3}  "
            f"error={stats.get('error', 0):>3}  "
            f"total={stats.get('total', 0):>3}"
        )

    print("\n" + "=" * 60)
    print("ОБЩАЯ СТАТИСТИКА")
    print("=" * 60)
    for k, v in totals.items():
        print(f"{k:>10}: {v}")

    failed = totals["failed"] + totals["error"]
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
