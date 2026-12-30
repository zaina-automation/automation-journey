"""
Day 3 — Python Fundamentals Part 1
Topic: Variables and Data Types (through a QA lens)

Run this file in PyCharm:
    Right-click on it -> Run 'day3_variables'
"""

# ============================================================
# Section 1 — Basic data types in a QA context
# ============================================================

# str (string) — text, always in quotes
bug_title = "Login button not clickable on Safari"
severity = "Critical"
assigned_to = "Zaina J."

# int (integer) — whole numbers
bug_id = 1024
retry_count = 3
days_open = 5

# float — decimal numbers
response_time_seconds = 2.45
cpu_usage_percent = 87.3

# bool — True / False (capital T, capital F)
is_blocker = True
test_passed = False
is_reproducible = True


# ============================================================
# Section 2 — Checking types (very useful in QA automation)
# ============================================================

print("=" * 60)
print("SECTION 2 — Checking variable types")
print("=" * 60)

print(f"bug_title is of type: {type(bug_title).__name__}")   # str
print(f"bug_id is of type:    {type(bug_id).__name__}")      # int
print(f"response_time is:     {type(response_time_seconds).__name__}")  # float
print(f"is_blocker is:        {type(is_blocker).__name__}")  # bool


# ============================================================
# Section 3 — Printing a bug report (f-strings — your new best friend)
# ============================================================

print("\n" + "=" * 60)
print("SECTION 3 — Bug Report")
print("=" * 60)

print(f"Bug #{bug_id}")
print(f"Title:       {bug_title}")
print(f"Severity:    {severity}")
print(f"Assigned to: {assigned_to}")
print(f"Days open:   {days_open}")
print(f"Blocker?     {is_blocker}")
print(f"Response:    {response_time_seconds}s (CPU at {cpu_usage_percent}%)")


# ============================================================
# Section 4 — Type casting (converting between types)
# ============================================================

print("\n" + "=" * 60)
print("SECTION 4 — Type casting")
print("=" * 60)

# When reading from UI, numbers often arrive as strings.
# Example: a form input, an API response, or a CSV row.
response_text = "2.45"              # this is a STRING, not a number!
print(f"response_text = '{response_text}' (type: {type(response_text).__name__})")

# Can we add 1 to it as-is? Let's try safely:
# print(response_text + 1)   # <-- would crash with TypeError

# The fix: cast it first
response_number = float(response_text)
print(f"After float(): {response_number} + 1 = {response_number + 1}")

# int() truncates decimals (does NOT round)
days_as_text = "5"
print(f"int('5') = {int(days_as_text)}")

# bool() — any non-empty string is True, empty string is False
print(f"bool('any text') = {bool('any text')}")
print(f"bool('')         = {bool('')}")
print(f"bool(0)          = {bool(0)}")
print(f"bool(1)          = {bool(1)}")


# ============================================================
# Section 5 — Constants (by CONVENTION only, Python has no real constants)
# ============================================================

MAX_LOGIN_ATTEMPTS = 3
DEFAULT_TIMEOUT_SECONDS = 30
BASE_URL = "https://staging.example.com"

print("\n"+ "=" * 60)
print("SECTION 5 — Constants (UPPER_CASE by convention)")
print("=" * 60)
print(f"MAX_LOGIN_ATTEMPTS: {MAX_LOGIN_ATTEMPTS}")
print(f"TIMEOUT:            {DEFAULT_TIMEOUT_SECONDS}s")
print(f"BASE_URL:           {BASE_URL}")
print("BASE_URL:           {0} test{1}".format(BASE_URL,MAX_LOGIN_ATTEMPTS))
