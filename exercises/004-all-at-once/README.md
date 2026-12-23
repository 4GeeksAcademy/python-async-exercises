# `004` All at Once

The home page of an app needs three things: the profile, the messages and the photos. Each one takes 0.3 seconds to arrive, and the program waits for one before asking for the next.

While the program waits, it does nothing. It can use that time to ask for the other two.

`asyncio.gather` starts several coroutines at the same time and waits for all of them. It returns a list with their results, **in the same order you wrote them**:

```py
results = await asyncio.gather(
    boil_water(),
    toast_bread(),
)
```

## 📝 Instructions:

1. Click **Run** and look at the time. How long does it take, and why?

2. Change `load_page()` so it asks for the three things at the same time with `asyncio.gather`.

3. It must return the same list, in the same order. Don't change `fetch`.

## 📎 Expected result:

The time can change a little:

```text
['profile ready', 'messages ready', 'photos ready']
0.3 seconds
```

## 💡 Hints:

+ Inside `gather`, call the coroutines without `await`: `fetch("profile")`.

+ You need only one `await`, before `asyncio.gather`.
