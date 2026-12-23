import asyncio
from time import perf_counter

# Write your predictions here, in seconds
prediction_before = 0
prediction_after = 0


async def bake_bread():
    await asyncio.sleep(0.3)
    return "Bread ready"


async def set_table():
    await asyncio.sleep(0.2)
    return "Table ready"


async def make_dinner():
    bread = await bake_bread()
    table = await set_table()
    return [table, bread]


start = perf_counter()
print(asyncio.run(make_dinner()))
print(f"{perf_counter() - start:.1f} seconds")
