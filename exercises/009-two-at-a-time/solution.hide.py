import asyncio


async def send_email(name):
    print(f"Start {name}")
    await asyncio.sleep(0.1)  # Simulates the wait for the email service
    print(f"End {name}")
    return f"Sent to {name}"


async def send_with_limit(name, semaphore):
    async with semaphore:
        return await send_email(name)


async def send_all(names):
    semaphore = asyncio.Semaphore(2)
    return await asyncio.gather(*[send_with_limit(name, semaphore) for name in names])


print(asyncio.run(send_all(["Ana", "Luis", "Eva", "Tom", "Sara", "Leo"])))
