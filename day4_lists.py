"""
Day 4 — Python Fundamentals Part 2
Topic: Lists (through a QA lens)

A list is an ordered, mutable collection of items.
Think of it as a numbered list of test data.
"""

# ============================================================
# Section 1 — Creating lists
# ============================================================

# Empty list
bugs_found = []

# List with items (mixed types allowed — but usually bad practice)
test_cases = [
    "Login with valid credentials",
    "Login with invalid password",
    "Login with empty fields",
    "Login after 3 failed attempts",
    "Reset password flow"
]

# List of numbers (response times in ms)
response_times = [245, 312, 189, 501, 278, 199, 445]

# List of booleans (test pass/fail status)
test_results = [True, True, False, True, False, True]

print("=" * 60)
print("SECTION 1 — Our test data")
print("=" * 60)
print(f"Test cases:    {test_cases}")
print(f"Response times: {response_times}")
print(f"Test results:  {test_results}")


# ============================================================
# Section 2 — Accessing items by INDEX (0-based)
# ============================================================
# Positions:    [0]                              [1]    ...   [-1]
# Reverse:     [-5]                             [-4]    ...   [-1]

print("\n" + "=" * 60)
print("SECTION 2 — Accessing items")
print("=" * 60)

print(f"First test case:  {test_cases[0]}")
print(f"Second test case: {test_cases[1]}")
print(f"LAST test case:   {test_cases[-1]}")      # -1 = last item
print(f"Second to last:   {test_cases[-2]}")      # -2 = second to last


# ============================================================
# Section 3 — Length with len()
# ============================================================

print("\n" + "=" * 60)
print("SECTION 3 — How many items?")
print("=" * 60)

print(f"Total test cases: {len(test_cases)}")
print(f"Total API calls:  {len(response_times)}")


# ============================================================
# Section 4 — Adding items
# ============================================================

print("\n" + "=" * 60)
print("SECTION 4 — Adding items")
print("=" * 60)

# append() — adds to the END (most common)
bugs_found.append("Login button misaligned on mobile")
bugs_found.append("Cart total wrong for discounted items")
bugs_found.append("Logout doesn't clear session cookies")

print(f"Bugs found so far: {bugs_found}")
print(f"Total bugs: {len(bugs_found)}")

# insert() — adds at a specific position
test_cases.insert(0, "Smoke test: app loads")      # add at beginning
print(f"\nAfter insert at index 0:")
print(f"First test case now: {test_cases[0]}")


# ============================================================
# Section 5 — Removing items
# ============================================================

print("\n" + "=" * 60)
print("SECTION 5 — Removing items")
print("=" * 60)

# remove() — removes by VALUE (first match only)
bugs_found.remove("Cart total wrong for discounted items")
print(f"After remove: {bugs_found}")

# pop() — removes by INDEX (default: last). Returns the removed item.
last_bug = bugs_found.pop()
print(f"Popped: '{last_bug}'")
print(f"Remaining: {bugs_found}")


# ============================================================
# Section 6 — Checking membership with `in`
# ============================================================

print("\n" + "=" * 60)
print("SECTION 6 — Is it in the list?")
print("=" * 60)

critical_bug = "Login button misaligned on mobile"
print(f"Is '{critical_bug}' in our bug list? {critical_bug in bugs_found}")

missing_bug = "Database connection timeout"
print(f"Is '{missing_bug}' in our bug list? {missing_bug in bugs_found}")


# ============================================================
# Section 7 — Slicing (sublists) — powerful!
# ============================================================
# Syntax: list[start:end]  — end is EXCLUSIVE

print("\n" + "=" * 60)
print("SECTION 7 — Slicing")
print("=" * 60)

print(f"Full response times: {response_times}")
print(f"First 3 responses:   {response_times[:3]}")    # 0, 1, 2
print(f"Last 3 responses:    {response_times[-3:]}")
print(f"Middle 3 responses:  {response_times[2:5]}")   # index 2,3,4


# ============================================================
# Section 8 — Simple math on lists (QA gold!)
# ============================================================

print("\n" + "=" * 60)
print("SECTION 8 — Analyzing response times")
print("=" * 60)

print(f"Total requests:   {len(response_times)}")
print(f"Min response:     {min(response_times)} ms")
print(f"Max response:     {max(response_times)} ms")
print(f"Average response: {sum(response_times) / len(response_times):.2f} ms")
