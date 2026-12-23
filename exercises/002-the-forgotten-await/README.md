# `002` The Forgotten await

This is the most common mistake with asynchronous code. When you call a coroutine without `await`, its code **doesn't run**. You only get a coroutine object, like a recipe that nobody has cooked.

That's why the program prints something like this, instead of the price:

```text
Tea: <coroutine object get_price at 0x7f3a...>
```

You will also see the warning `coroutine 'get_price' was never awaited`. When you see one of those two texts, look for a missing `await`.

## 📝 Instructions:

1. Click **Run** and find the two texts.

2. Fix `price_label(product)`. Don't change `get_price`.

## 📎 Expected result:

```text
Tea: 3
Coffee: 4
```

## 💡 Hint:

+ `get_price(product)` creates the coroutine. `await` runs it and gives you its result.
