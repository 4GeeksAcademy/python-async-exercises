# `008` Cancel the Slow One

Somebody starts a download, sees that it's very slow and clicks **Cancel**. The program should stop it at that moment, instead of waiting until the end.

A task that has already started can be stopped with `task.cancel()`:

```py
task = asyncio.create_task(wash_clothes())
await asyncio.sleep(1)
task.cancel()
```

When you wait for a cancelled task, Python raises a `CancelledError`. The code to react to it is **already written** in `app.py`, with `try` and `except`. How it works is outside the scope of these exercises: leave it as it is.

## 📝 Instructions:

1. Click **Run**. The second download takes 1 second, even though the person cancelled it.

2. In `download_and_cancel(delay)`, cancel the task when the person clicks Cancel. It is only one line.

3. Look at the first download: it had already finished. What happens if you cancel a task that has finished?

## 📎 Expected result:

```text
Start
End
Download ready
Start
Download cancelled
```

## 💡 Hint:

+ `task.cancel()` has no `await`: it asks the task to stop and continues.
