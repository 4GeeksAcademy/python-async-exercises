import asyncio

prices = {"Tea": 3, "Coffee": 4, "Juice": 5}


async def get_price(product):
    await asyncio.sleep(0.1)  # Simulates the wait for a server
    return prices[product]


async def price_label(product):
    price = await get_price(product)
    return f"{product}: {price}"


async def main():
    print(await price_label("Tea"))
    print(await price_label("Coffee"))


asyncio.run(main())
