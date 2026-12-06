import json
import re
import subprocess
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

PINNED_COMMIT = "11c90dd248b4d144a8ded297c40d14685087730f"
REPO_ROOT = Path(__file__).resolve().parents[2]
PEPS_DIR = REPO_ROOT / "data" / "peps"
OUTPUT_DIR = REPO_ROOT / "output"

HEADER_RE = re.compile(r"^([A-Za-z-]+):\s*(.*)$")
DATE_FORMATS = ("%d-%b-%Y", "%d %b %Y", "%Y-%m-%d", "%d-%B-%Y")
GOVERNANCE_CUTOFF_YEAR = 2019


def run_git(args: list[str]) -> str:
    result = subprocess.run(
        ["git", "-C", str(PEPS_DIR), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )
    return result.stdout


def list_pep_paths() -> list[str]:
    raw = run_git(["ls-tree", "-r", "--name-only", PINNED_COMMIT])
    paths = []
    for line in raw.splitlines():
        if re.match(r"^(peps/)?pep-\d{4}\.(rst|txt)$", line):
            paths.append(line)
    return sorted(paths)


def parse_headers(content: str) -> dict[str, str]:
    headers: dict[str, str] = {}
    current_key: str | None = None
    for line in content.splitlines():
        if not line.strip():
            if headers:
                break
            continue
        match = HEADER_RE.match(line)
        if match and not line.startswith(" "):
            current_key = match.group(1).strip()
            headers[current_key] = match.group(2).strip()
        elif current_key and line.startswith((" ", "\t")):
            headers[current_key] = f"{headers[current_key]} {line.strip()}"
        elif headers:
            break
    return headers


def parse_date(raw_date: str | None) -> datetime | None:
    if not raw_date:
        return None
    cleaned = raw_date.strip().split(",")[0].strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(cleaned, fmt)
        except ValueError:
            continue
    return None


def parse_authors(raw_author: str | None) -> list[str]:
    if not raw_author:
        return []
    without_emails = re.sub(r"<[^>]+>", "", raw_author)
    without_parens = re.sub(r"\([^)]+\)", "", without_emails)
    authors = []
    for part in without_parens.split(","):
        name = " ".join(part.strip().split())
        if name and name.lower() not in {"jr.", "jr", "sr.", "sr", "iii"}:
            authors.append(name)
    return authors


def get_status_commit_date(pep_path: str, target_statuses: tuple[str, ...]) -> datetime | None:
    log_out = run_git(
        [
            "log",
            PINNED_COMMIT,
            "--follow",
            "--reverse",
            "--format=%ct",
            "-p",
            "--",
            pep_path,
        ]
    )
    current_ts: int | None = None
    for line in log_out.splitlines():
        if line.isdigit() and len(line) >= 9:
            current_ts = int(line)
        elif line.startswith("+Status:") and current_ts is not None:
            status_val = line.split(":", 1)[1].strip()
            if status_val in target_statuses:
                return datetime.utcfromtimestamp(current_ts)
    return None


def analyze() -> dict:
    pep_paths = list_pep_paths()
    records = []
    excluded = []

    for path in pep_paths:
        content = run_git(["show", f"{PINNED_COMMIT}:{path}"])
        headers = parse_headers(content)
        pep_num = headers.get("PEP", "")
        status = headers.get("Status", "").strip()
        if not pep_num or not status:
            excluded.append({"path": path, "reason": "Missing PEP number or Status header"})
            continue

        created_dt = parse_date(headers.get("Created"))
        authors = parse_authors(headers.get("Author"))
        records.append(
            {
                "pep": int(pep_num),
                "path": path,
                "title": headers.get("Title", ""),
                "status": status,
                "type": headers.get("Type", "Unknown"),
                "created": created_dt,
                "authors": authors,
            }
        )

    status_counts = Counter(r["status"] for r in records)
    terminal_negative = status_counts["Rejected"] + status_counts["Withdrawn"]
    terminal_positive = status_counts["Final"] + status_counts["Accepted"] + status_counts["Active"]

    durations_by_status: dict[str, list[int]] = defaultdict(list)
    missing_dates_for_duration = 0
    for r in records:
        if r["status"] in {"Final", "Accepted", "Rejected", "Withdrawn"}:
            if not r["created"]:
                missing_dates_for_duration += 1
                continue
            decision_dt = get_status_commit_date(
                r["path"], ("Final", "Accepted", "Rejected", "Withdrawn")
            )
            if decision_dt and decision_dt >= r["created"]:
                days = (decision_dt - r["created"]).days
                durations_by_status[r["status"]].append(days)

    duration_stats = {}
    for status, days_list in durations_by_status.items():
        sorted_days = sorted(days_list)
        mid = len(sorted_days) // 2
        median = (
            sorted_days[mid]
            if len(sorted_days) % 2 == 1
            else (sorted_days[mid - 1] + sorted_days[mid]) / 2
        )
        duration_stats[status] = {
            "count_measured": len(sorted_days),
            "median_days": round(median, 1),
            "mean_days": round(sum(sorted_days) / len(sorted_days), 1),
        }

    author_counts: Counter[str] = Counter()
    first_year_by_author: dict[str, int] = {}
    for r in sorted(records, key=lambda x: x["pep"]):
        year = r["created"].year if r["created"] else None
        for author in r["authors"]:
            author_counts[author] += 1
            if year and author not in first_year_by_author:
                first_year_by_author[author] = year

    new_authors_per_year = Counter(first_year_by_author.values())
    total_authorships = sum(author_counts.values())
    top_10_share = (
        round(sum(c for _, c in author_counts.most_common(10)) / total_authorships * 100, 1)
        if total_authorships
        else 0.0
    )

    era_stats: dict[str, Counter] = {"pre_2019": Counter(), "2019_plus": Counter()}
    for r in records:
        if r["created"]:
            era = "2019_plus" if r["created"].year >= GOVERNANCE_CUTOFF_YEAR else "pre_2019"
            era_stats[era]["total"] += 1
            era_stats[era][r["status"]] += 1

    return {
        "pinned_commit": PINNED_COMMIT,
        "total_files_matched": len(pep_paths),
        "valid_peps_parsed": len(records),
        "excluded_records": excluded,
        "status_counts": dict(status_counts.most_common()),
        "terminal_summary": {
            "positive_final_accepted_active": terminal_positive,
            "negative_rejected_withdrawn": terminal_negative,
        },
        "time_to_decision_days": duration_stats,
        "missing_created_dates_in_terminal": missing_dates_for_duration,
        "participation": {
            "distinct_authors": len(author_counts),
            "total_author_slots": total_authorships,
            "top_10_authors": author_counts.most_common(10),
            "top_10_share_pct": top_10_share,
            "new_authors_by_year": dict(sorted(new_authors_per_year.items())),
        },
        "governance_shift_2019": {
            "pre_2019": dict(era_stats["pre_2019"]),
            "2019_plus": dict(era_stats["2019_plus"]),
        },
        "spot_checks": [
            {
                "pep": r["pep"],
                "title": r["title"],
                "status": r["status"],
                "created": r["created"].strftime("%Y-%m-%d") if r["created"] else None,
                "authors": r["authors"],
            }
            for r in records
            if r["pep"] in {1, 8, 572, 634}
        ],
    }


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results = analyze()
    out_file = OUTPUT_DIR / "results.json"
    out_file.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
