
transaction_id = 10001
amount = 45.50
currency = "JOD"
customer_email = "zaina@gmail.com"
is_approved = True
response_time_ms = 350

print("=" * 60)
print("TRANSACTION REPORT")
print("=" * 60)
print(f"ID:            #{transaction_id}")
print(f"Customer:      {customer_email}")
print(f"Amount:        {amount :.2f} {currency}")
print(f"Amount (int):  {int(amount)} {currency}")
print(f"Approved:      {is_approved}")
print(f"Response:      {response_time_ms} ms")
print(f"Response:      {response_time_ms/1000 :.3f} seconds")  # ✅ unit fixed
print("=" * 60)

