# `009` De dos en dos

Un programa tiene que enviar 6 emails. Los envía todos a la vez con `gather`, y el servicio de correo lo ha bloqueado: solo acepta **2 a la vez**.

Enviarlos de uno en uno funcionaría, pero sería la forma más lenta. Necesitas algo intermedio.

Un **semáforo** funciona como la puerta de una tienda pequeña: deja entrar a un número fijo de personas. Cuando está llena, la siguiente espera fuera hasta que alguien sale.

```py
door = asyncio.Semaphore(3)


async def enter(person):
    async with door:
        await buy_something(person)
```

`async with` espera hasta que hay un sitio libre y, cuando terminan sus líneas, el sitio vuelve a quedar libre.

## 📝 Instrucciones:

1. Haz clic en **Run**. Los 6 emails empiezan a la vez.

2. Cambia el programa para que nunca haya más de 2 llamadas a `send_email` al mismo tiempo. Usa un `asyncio.Semaphore`.

3. `send_all(names)` debe retornar los resultados de todos los emails, en el mismo orden. No cambies `send_email`.

## 📎 Resultado esperado:

Los emails empiezan y terminan por parejas:

```text
Start Ana
Start Luis
End Ana
End Luis
Start Eva
Start Tom
...
```

## 💡 Pistas:

+ Crea el semáforo dentro de `send_all` y pásalo a `send_with_limit` como parámetro.

+ Todos los emails deben usar **el mismo** semáforo. Si cada uno crea el suyo, no hay límite.

+ Sigues necesitando `gather`: ahora llama a `send_with_limit` en lugar de a `send_email`.
