import asyncio
from time import perf_counter


async def fetch(name):
    await asyncio.sleep(0.3)  # Simulates the wait for a server
    return f"{name} ready"


async def load_page():
    profile = await fetch("profile")
    messages = await fetch("messages")
    photos = await fetch("photos")
    return [profile, messages, photos]


start = perf_counter()
print(asyncio.run(load_page()))
print(f"{perf_counter() - start:.1f} seconds")
