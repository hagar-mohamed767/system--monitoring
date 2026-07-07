import time

print("SYSTEM MONITOR STARTED")
print("=" * 30)

while True:
    print(f"Time: {time.strftime('%H:%M:%S')}")
    print("CPU: 25% (example)")
    print("Memory: 2.4 GB used")
    print("-" * 30)
    time.sleep(3)
