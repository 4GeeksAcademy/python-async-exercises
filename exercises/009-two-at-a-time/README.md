# `009` Two at a Time

A program has to send 6 emails. It sends them all at the same time with `gather`, and the email service has blocked it: it only accepts **2 at a time**.

Sending them one by one would work, but it would be the slowest way. You need something in the middle.

A **semaphore** works like the door of a small shop: it lets in a fixed number of people. When it is full, the next one waits outside until somebody leaves.

```py
door = asyncio.Semaphore(3)


async def enter(person):
    async with door:
        await buy_something(person)
```

`async with` waits until there is a free place, and when its lines finish, the place is free again.

## 📝 Instructions:

1. Click **Run**. The 6 emails start at the same time.

2. Change the program so there are never more than 2 calls to `send_email` at the same time. Use an `asyncio.Semaphore`.

3. `send_all(names)` must return the results of all the emails, in the same order. Don't change `send_email`.

## 📎 Expected result:

The emails start and finish in pairs:

```text
Start Ana
Start Luis
End Ana
End Luis
Start Eva
Start Tom
...
```

## 💡 Hints:

+ Create the semaphore inside `send_all`, and give it to `send_with_limit` as a parameter.

+ All the emails must use **the same** semaphore. If each one creates its own, there is no limit.

+ You still need `gather`: now it calls `send_with_limit` instead of `send_email`.
