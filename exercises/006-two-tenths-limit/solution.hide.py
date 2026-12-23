import asyncio


async def weather_service(delay):
    await asyncio.sleep(delay)  # Simulates the wait for a server
    return "Sunny"


async def get_weather(delay):
    try:
        async with asyncio.timeout(0.2):
            return await weather_service(delay)
    except TimeoutError:  # Python comes here when the time runs out
        return "No answer. Try again later"


async def main():
    print(await get_weather(0.05))
    print(await get_weather(2))


asyncio.run(main())
