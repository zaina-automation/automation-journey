# 1. قائمة بأسماء الـ endpoints
endpoints = [
    "/api/login",
    "/api/products",
    "/api/cart",
    "/api/checkout",
    "/api/payment",
    "/api/user/profile",
    "/api/orders",
    "/api/logout",
    "/api/search",
    "/api/notifications"
]

# 2. قائمة بأوقات الاستجابة (بالـ ms)
response_times = [120, 450, 230, 890, 1250, 180, 340, 95, 670, 410]
item = "/api/payment"

print(f"Number of endpoints: {len(endpoints)}")
print(f"The Fast One : {endpoints[response_times.index(min(response_times))]} {min(response_times)} ms")
print(f"The Slow One : {endpoints[response_times.index(max(response_times))]} {max(response_times)} ms")
print(f"Average response times: {sum(response_times) / len(response_times):.2f}")
print(f"The first endpoints : {endpoints[:3]}")
print(f"Is item in list ? {item in endpoints }")



