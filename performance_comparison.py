
import urllib.request
import time
import statistics

URL = "http://127.0.0.1:5000/health"
loads = [100, 500, 1000]

print("PERFORMANCE COMPARISON TEST")
print("-" * 55)

for total in loads:
    latencies = []

    start = time.perf_counter()

    for i in range(total):
        request_start = time.perf_counter()

        with urllib.request.urlopen(URL, timeout=10) as response:
            response.read()

        request_end = time.perf_counter()
        latencies.append((request_end - request_start) * 1000)

    elapsed = time.perf_counter() - start

    print(f"\nRequests: {total}")
    print(f"Successful: {len(latencies)}")
    print(f"Throughput: {total / elapsed:.2f} requests/sec")
    print(f"Average Latency: {statistics.mean(latencies):.3f} ms")
    print(f"P95 Latency: {sorted(latencies)[int(0.95 * (total - 1))]:.3f} ms")

print("\nComparison Test Completed!")
