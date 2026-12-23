# `003` Predict the Time

Before you write asynchronous code, you have to be able to answer this question: **how long is it going to take?**

There are two rules:

- If one `await` goes after another, the times are **added up**.
- Inside `asyncio.gather`, the coroutines wait at the same time, so it takes as long as the **slowest** one:

```py
await asyncio.gather(wait(1), wait(5))  # 5 seconds, not 6
```

## 📝 Instructions:

1. **Don't click Run yet.** Read `one_by_one`, `together` and `mixed` in `app.py`. Don't change them.

2. Write how many seconds you think each one takes, in the three variables that start with `prediction`.

3. Now click **Run** and compare your predictions with the real times.

4. If one of them is different, find out why before you correct it.

## 📎 Example:

With a function that waits for 0.1 seconds twice, one after the other, the prediction would be `0.2`.

## 💡 Hint:

+ For `mixed`, first calculate how long the `gather` takes, and then add the other wait.
