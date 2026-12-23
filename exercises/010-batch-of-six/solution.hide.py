import asyncio
from time import perf_counter

# Write your predictions here, in seconds
prediction_limit_2 = 0.6
prediction_limit_3 = 0.4


async def resize(photo):
    await asyncio.sleep(0.2)  # Simulates the wait for the service
    return f"{photo} small"


async def resize_with_limit(photo, semaphore):
    async with semaphore:
        return await resize(photo)


async def resize_all(photos, limit):
    semaphore = asyncio.Semaphore(limit)
    return await asyncio.gather(*[resize_with_limit(photo, semaphore) for photo in photos])


for limit in [2, 3]:
    start = perf_counter()
    print(asyncio.run(resize_all(["A", "B", "C", "D", "E", "F"], limit)))
    print(f"Limit {limit}: {perf_counter() - start:.1f} seconds")
