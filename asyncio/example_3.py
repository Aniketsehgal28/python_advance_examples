'''
Measure Time Difference (Why asyncio is FAST)

Let’s compare sequential vs asyncio.gather.
'''


import asyncio
import time

async def task(name, seconds):
    await asyncio.sleep(seconds)
    print(f"{name} done!")

async def sequential():
    await task("A", 2)
    await task("B", 2)

async def concurrent():
    await asyncio.gather(
        task("A", 2),
        task("B", 2)
    )

print("Sequential:")
start = time.time()
asyncio.run(sequential())
print("Time:", time.time() - start)

print("\nConcurrent:")
start = time.time()
asyncio.run(concurrent())
print("Time:", time.time() - start)


'''
🚀 Boom! Concurrency saves time by not waiting 
for one task to finish before starting the next.
'''