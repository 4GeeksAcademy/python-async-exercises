# `006` Two-Tenths Limit

A weather service usually answers fast, but sometimes it takes 2 seconds. Nobody wants to look at an empty screen for that long: if there is no answer in **0.2 seconds**, the app should show a message.

A **timeout** is the maximum time you are going to wait:

```py
async with asyncio.timeout(1):
    await something_slow()
```

`async with` is like the `with` you use to open files: it applies to the lines inside it. If they take longer than 1 second, Python stops waiting and raises a `TimeoutError`.

The code to react to that error is **already written** in `app.py`: Python tries the lines inside `try` and, if the time runs out, it goes to `except TimeoutError`. How it works is outside the scope of these exercises: leave it as it is.

## 📝 Instructions:

1. Click **Run**. The second answer takes 2 seconds to arrive.

2. In `get_weather(delay)`, add a timeout of 0.2 seconds around the line that waits for the service.

3. Leave `try`, `except` and `weather_service` as they are.

## 📎 Expected result:

```text
Sunny
No answer. Try again later
```

## 💡 Hint:

+ The line with `await` goes inside `async with`, with 4 more spaces.
