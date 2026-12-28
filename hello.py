"""
First day of my Automation QA journey.
Author: Zaina J.
"""


def greet_tester(name: str, years_in_qa: int) -> str:
    """Return a motivational greeting for a QA tester."""
    return f"Hi {name}! {years_in_qa} years in QA — ready to automate!"


def count_bugs_by_severity(bugs: list[dict]) -> dict:
    """
    Count bugs by their severity.

    Args:
        bugs: List of bug dicts, each with a 'severity' key.

    Returns:
        A dict mapping severity -> count.
    """
    counts = {}
    for bug in bugs:
        severity = bug.get("severity", "Unknown")
        counts[severity] = counts.get(severity, 0) + 1
    return counts


if __name__ == "__main__":
    # Greeting
    print(greet_tester("Zaina", 2))

    # Example bug list a QA might deal with
    today_bugs = [
        {"id": "BUG-001", "title": "Login fails on Safari", "severity": "Critical"},
        {"id": "BUG-002", "title": "Checkout button misaligned", "severity": "Low"},
        {"id": "BUG-003", "title": "Password reset email missing", "severity": "Critical"},
        {"id": "BUG-004", "title": "Typo in footer", "severity": "Low"},
        {"id": "BUG-005", "title": "Cart total wrong for discounts", "severity": "High"},
    ]

    print(f"\nTotal bugs today: {len(today_bugs)}")
    print("Breakdown by severity:")
    for severity, count in count_bugs_by_severity(today_bugs).items():
        print(f"  {severity}: {count}")
