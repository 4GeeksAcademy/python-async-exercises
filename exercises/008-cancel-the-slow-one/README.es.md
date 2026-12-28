# `008` Cancela la lenta

Alguien empieza una descarga, ve que va muy lenta y hace clic en **Cancelar**. El programa debería detenerla en ese momento, en lugar de esperar hasta el final.

Una tarea que ya empezó se puede detener con `task.cancel()`:

```py
task = asyncio.create_task(wash_clothes())
await asyncio.sleep(1)
task.cancel()
```

Cuando esperas una tarea cancelada, Python lanza un `CancelledError`. El código para reaccionar ya está **escrito** en `app.py`, con `try` y `except`. Cómo funciona está fuera del alcance de estos ejercicios: déjalo como está.

## 📝 Instrucciones:

1. Haz clic en **Run**. La segunda descarga tarda 1 segundo, aunque la persona la canceló.

2. En `download_and_cancel(delay)`, cancela la tarea cuando la persona hace clic en Cancelar. Es una sola línea.

3. Mira la primera descarga: ya había terminado. ¿Qué pasa si cancelas una tarea que ya terminó?

## 📎 Resultado esperado:

```text
Start
End
Download ready
Start
Download cancelled
```

## 💡 Pista:

+ `task.cancel()` no lleva `await`: le pide a la tarea que se detenga y continúa.
