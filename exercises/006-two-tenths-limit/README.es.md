# `006` Límite de dos décimas

Un servicio del tiempo suele responder rápido, pero a veces tarda 2 segundos. Nadie quiere mirar una pantalla vacía tanto rato: si no hay respuesta en **0.2 segundos**, la app debe mostrar un mensaje.

Un **timeout** es el tiempo máximo que vas a esperar:

```py
async with asyncio.timeout(1):
    await something_slow()
```

`async with` es como el `with` que usas para abrir archivos: se aplica a las líneas que tiene dentro. Si tardan más de 1 segundo, Python deja de esperar y lanza un `TimeoutError`.

El código que reacciona a ese error **ya está escrito** en `app.py`: Python intenta ejecutar las líneas de `try` y, si se acaba el tiempo, pasa a `except TimeoutError`. Cómo funciona está fuera del alcance de estos ejercicios: déjalo como está.

## 📝 Instrucciones:

1. Haz clic en **Run**. La segunda respuesta tarda 2 segundos en llegar.

2. En `get_weather(delay)`, añade un timeout de 0.2 segundos alrededor de la línea que espera al servicio.

3. Deja `try`, `except` y `weather_service` como están.

## 📎 Resultado esperado:

```text
Sunny
No answer. Try again later
```

## 💡 Pista:

+ La línea con `await` va dentro de `async with`, con 4 espacios más.
