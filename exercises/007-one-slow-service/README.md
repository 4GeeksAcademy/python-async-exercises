# `007` One Slow Service

The home page asks three services at the same time. The weather is slow today, and because of it, the page shows **nothing**: the news and the music arrived in time, but they are lost too.

The problem is where the timeout is. Now there is one for all of them, so when the time runs out, Python cancels the whole `gather`. If each service has **its own** timeout, only the slow one fails.

As in the exercise of the two-tenths limit, `try` and `except` are already written. You only have to move them.

## 📝 Instructions:

1. Click **Run** and look at the result.

2. Move the timeout of 0.2 seconds from `load_page` to `ask`. If a service doesn't answer in time, `ask` returns its name and `: no answer`, such as `weather: no answer`.

3. `load_page` returns the results of all the services, in the same order. Don't change `call_service`.

## 📎 Expected result:

```text
['news ready', 'weather: no answer', 'music ready']
```

## 💡 Hints:

+ In `load_page`, only the line with `gather` is left.

+ `gather(*[...])` gives `gather` each item of the list separately, as if you had written them one by one.
