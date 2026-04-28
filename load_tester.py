import asyncio
import sys
import time

async def fetch(url):
    # Simulated async network request
    await asyncio.sleep(0.05)
    return 200

async def benchmark(url, requests):
    print(f"[*] Benching {url} with {requests} concurrent requests...")
    start = time.time()
    
    tasks = [fetch(url) for _ in range(requests)]
    results = await asyncio.gather(*tasks)
    
    duration = time.time() - start
    success_rate = (results.count(200) / len(results)) * 100
    
    print(f"\n[RESULTS]")
    print(f"Time Taken:   {duration:.3f} seconds")
    print(f"Requests/Sec: {(requests / duration):.2f}")
    print(f"Success Rate: {success_rate:.1f}%")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python load_tester.py <URL> <num_requests>")
        sys.exit(1)
    asyncio.run(benchmark(sys.argv[1], int(sys.argv[2])))
