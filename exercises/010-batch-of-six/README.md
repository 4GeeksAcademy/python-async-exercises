# `010` Batch of Six

Time to put everything together. A program has to resize 6 photos in a service, and each one takes 0.2 seconds. Now it does it one by one, so it takes 1.2 seconds.

The service accepts several photos at the same time, but the limit depends on what you pay: 2, 3 or more. That's why the limit is a **parameter**.

With a limit of 2, the photos go in groups: 2, then 2, and then 2.

## 📝 Instructions:

1. **Before you write code**, predict how many seconds the 6 photos will take with a limit of 2 and with a limit of 3. Write it in `prediction_limit_2` and `prediction_limit_3`.

2. Change `resize_all(photos, limit)` so there are never more than `limit` photos at the same time, and never fewer if there are photos waiting.

3. It returns a list with all the results, in the same order as `photos`. Don't change `resize`.

4. Click **Run** and compare the real times with your predictions.

## 📎 Expected result:

The list has the 6 photos in the same order, with both limits:

```text
['A small', 'B small', 'C small', 'D small', 'E small', 'F small']
```

## 💡 Hints:

+ For each prediction: how many groups are there, and how long does each one take?

+ You need the same pieces as in the previous exercise: an `asyncio.Semaphore`, a coroutine that uses it with `async with`, and `gather`.

+ `asyncio.gather(*[...])` receives a list of coroutines and keeps their order.
