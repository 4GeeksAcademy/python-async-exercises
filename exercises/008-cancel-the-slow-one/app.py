import asyncio


async def download(delay):
    print("Start")
    await asyncio.sleep(delay)  # Simulates the time of the download
    print("End")
    return "Download ready"


async def download_and_cancel(delay):
    task = asyncio.create_task(download(delay))
    await asyncio.sleep(0.2)  # The person looks at the screen for a moment
    # The person clicks Cancel. Cancel the task here

    try:
        return await task
    except asyncio.CancelledError:  # Python comes here when the task is cancelled
        return "Download cancelled"


async def main():
    print(await download_and_cancel(0.05))
    print(await download_and_cancel(1))


asyncio.run(main())
