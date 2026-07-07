import time
import psutil

print("📊 SYSTEM MONITOR (REAL DATA)")
print("=" * 40)

while True:
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    
    print(f"Time: {time.strftime('%H:%M:%S')}")
    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory.percent}%")
    print(f"Available Memory: {memory.available / (1024**3):.2f} GB")
    print("-" * 40)
    time.sleep(3)
