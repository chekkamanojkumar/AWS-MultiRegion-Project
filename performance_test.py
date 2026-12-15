
import urllib.request
import time
import statistics

URL = "http://127.0.0.1:5000/health"
TOTAL_REQUESTS = 500

latencies = []

print("AWS Multi-Region Performance Test Started")

start = time.perf_counter()

for i in range(TOTAL_REQUESTS):
    request_start = time.perf_counter()

    with urllib.request.urlopen(URL) as response:
        response.read()

    request_end = time.perf_counter()
    latencies.append((request_end - request_start) * 1000)

end = time.perf_counter()

elapsed = end - start
sorted_latencies = sorted(latencies)

def percentile(values, p):
    index = int((p / 100) * (len(values) - 1))
    return values[index]

print("\n--- PERFORMANCE RESULTS ---")
print("Total Requests:", TOTAL_REQUESTS)
print("Successful Requests:", len(latencies))
print("Total Time:", round(elapsed, 3), "seconds")
print("Throughput:", round(TOTAL_REQUESTS / elapsed, 2), "requests/sec")
print("Average Latency:", round(statistics.mean(latencies), 3), "ms")
print("P50 Latency:", round(percentile(sorted_latencies, 50), 3), "ms")
print("P95 Latency:", round(percentile(sorted_latencies, 95), 3), "ms")
print("P99 Latency:", round(percentile(sorted_latencies, 99), 3), "ms")

print("\nPerformance Test Completed!")
