# `005` Start It Now

You put the bread in the oven and, **while it bakes**, you set the table. You don't look at the oven until it finishes.

`asyncio.create_task` starts a coroutine and lets you continue. When you need its result, you wait for it with `await`:

```py
task = asyncio.create_task(wash_clothes())  # It starts, and the program continues
await sweep_floor()  # The washing machine works in the meantime
clothes = await task  # Now it waits for what is left
```

If you write the two things in one line, `await asyncio.create_task(...)`, you wait right there and gain nothing.

## 📝 Instructions:

1. Read `make_dinner` and, **before clicking Run**, write in `prediction_before` how many seconds it takes now.

2. Think about how long it will take if the bread bakes while you set the table. Write it in `prediction_after`.

3. Change `make_dinner` to do it, with `asyncio.create_task`. It must return the same list. Don't change `bake_bread` or `set_table`.

4. Click **Run** and compare the real time with `prediction_after`.

## 📎 Expected result:

```text
['Table ready', 'Bread ready']
```

## 💡 Hints:

+ Create the task **before** setting the table, and wait for it after.

+ When the table is ready, the bread has been in the oven for a while already.
