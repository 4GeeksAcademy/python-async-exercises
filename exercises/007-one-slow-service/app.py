import asyncio


async def call_service(name, delay):
    await asyncio.sleep(delay)  # Simulates the wait for a server
    return f"{name} ready"


async def ask(name, delay):
    return await call_service(name, delay)


async def load_page(services):
    try:
        async with asyncio.timeout(0.2):
            return await asyncio.gather(*[ask(name, delay) for name, delay in services])
    except TimeoutError:  # Python comes here when the time runs out
        return ["no answer"]


services = [("news", 0.05), ("weather", 2), ("music", 0.1)]
print(asyncio.run(load_page(services)))
