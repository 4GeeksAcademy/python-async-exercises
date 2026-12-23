import asyncio


async def send_email(name):
    print(f"Start {name}")
    await asyncio.sleep(0.1)  # Simulates the wait for the email service
    print(f"End {name}")
    return f"Sent to {name}"


async def send_with_limit(name, semaphore):
    # Your code here
    return None


async def send_all(names):
    return await asyncio.gather(*[send_email(name) for name in names])


print(asyncio.run(send_all(["Ana", "Luis", "Eva", "Tom", "Sara", "Leo"])))
