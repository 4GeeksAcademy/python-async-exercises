import asyncio
from time import perf_counter

# Write your predictions here, in seconds, before you click Run
prediction_one_by_one = 0.5
prediction_together = 0.3
prediction_mixed = 0.4


async def wait(seconds):
    await asyncio.sleep(seconds)


async def one_by_one():
    await wait(0.3)
    await wait(0.2)


async def together():
    await asyncio.gather(wait(0.3), wait(0.2))


async def mixed():
    await wait(0.1)
    await asyncio.gather(wait(0.3), wait(0.2), wait(0.1))


def measure(coroutine):
    start = perf_counter()
    asyncio.run(coroutine)
    return round(perf_counter() - start, 1)


print(f"one_by_one: you said {prediction_one_by_one}, and it took {measure(one_by_one())}")
print(f"together: you said {prediction_together}, and it took {measure(together())}")
print(f"mixed: you said {prediction_mixed}, and it took {measure(mixed())}")
