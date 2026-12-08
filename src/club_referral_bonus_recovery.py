"""Club Referral Bonus Recovery."""
import argparse
import json
import sys
from pathlib import Path
class MarkUnavailable(Exception):
    """Indicate a simulated refusal before changing the enrollment mark."""


def mark_used(marks, member, available):
    """Record the usage mark or raise the simulator's definite refusal."""
    if available is not True:
        raise MarkUnavailable(member)
    marks.add(member)


def run(data):
    """Grant an eligible synthetic referral bonus with compensation."""
    member = data["member"]
    if data["invited"] is not True:
        raise ValueError("a referral is required")
    marks, lessons, journal = set(), set(), []
    for attempt_id, attempt in enumerate(data["attempts"], 1):
        if member in marks:
            steps = ["already_used"]
        else:
            lessons.add(attempt_id)
            steps = ["grant"]
            try:
                mark_used(marks, member, attempt["mark_available"])
            except MarkUnavailable:
                lessons.remove(attempt_id)
                steps.extend(("mark_failed", "compensate"))
            else:
                steps.append("marked")
        journal.append({"attempt": attempt_id, "steps": steps, "balance": len(lessons), "marked": member in marks})
    return {"member": member, "free_lessons": len(lessons), "used_mark": member in marks, "journal": journal}


def main():
    """Read one JSON scenario and print its result."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = run(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, KeyError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0
