# `001` First Coroutine

Many programs spend most of their time **waiting**: for a website, a database or a file. Asynchronous code lets the program do other things during that wait.

The first piece is the **coroutine**, a function that can pause. It is written with `async def`:

```py
import asyncio


async def boil_water():
    await asyncio.sleep(2)
    return "Water ready"


print(asyncio.run(boil_water()))
```

- `await` means "pause here until this finishes".
- `asyncio.sleep(2)` waits for 2 seconds. In these exercises, it takes the place of a real wait.
- `asyncio.run(...)` starts the coroutine from normal code. You write it only once, at the end of the program.

## 📝 Instructions:

1. Create a coroutine called `greet` that receives a `name`.

2. It waits for 0.1 seconds with `asyncio.sleep`, and then it returns `Hello, ` and the name.

3. At the end of the program, print the result of `greet("Ana")` with `asyncio.run`.

## 📎 Expected result:

```text
Hello, Ana
```

## 💡 Hint:

+ The line with `asyncio.sleep` needs an `await` before it.
