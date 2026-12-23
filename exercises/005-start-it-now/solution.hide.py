import asyncio
from time import perf_counter

# Write your predictions here, in seconds
prediction_before = 0.5
prediction_after = 0.3


async def bake_bread():
    await asyncio.sleep(0.3)
    return "Bread ready"


async def set_table():
    await asyncio.sleep(0.2)
    return "Table ready"


async def make_dinner():
    task = asyncio.create_task(bake_bread())
    table = await set_table()
    bread = await task
    return [table, bread]


start = perf_counter()
print(asyncio.run(make_dinner()))
print(f"{perf_counter() - start:.1f} seconds")
