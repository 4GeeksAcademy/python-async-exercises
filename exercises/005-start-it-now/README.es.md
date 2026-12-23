# `005` Empieza ahora

Metes el pan en el horno y, **mientras se hornea**, pones la mesa. No te quedas mirando el horno hasta que termina.

`asyncio.create_task` inicia una corrutina y te deja continuar. Cuando necesitas su resultado, lo esperas con `await`:

```py
task = asyncio.create_task(wash_clothes())  # It starts, and the program continues
await sweep_floor()  # The washing machine works in the meantime
clothes = await task  # Now it waits for what is left
```

Si escribes las dos cosas en una línea, `await asyncio.create_task(...)`, esperas ahí mismo y no ganas nada.

## 📝 Instrucciones:

1. Lee `make_dinner` y, **antes de hacer clic en Run**, escribe en `prediction_before` cuántos segundos tarda ahora.

2. Piensa cuánto tardará si el pan se hornea mientras pones la mesa. Escríbelo en `prediction_after`.

3. Cambia `make_dinner` para que lo haga, con `asyncio.create_task`. Debe retornar la misma lista. No cambies `bake_bread` ni `set_table`.

4. Haz clic en **Run** y compara el tiempo real con `prediction_after`.

## 📎 Resultado esperado:

```text
['Table ready', 'Bread ready']
```

## 💡 Pistas:

+ Crea la tarea **antes** de poner la mesa y espérala después.

+ Cuando la mesa está lista, el pan ya lleva un rato en el horno.
