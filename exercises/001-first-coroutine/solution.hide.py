import asyncio


async def greet(name):
    await asyncio.sleep(0.1)
    return f"Hello, {name}"


print(asyncio.run(greet("Ana")))
