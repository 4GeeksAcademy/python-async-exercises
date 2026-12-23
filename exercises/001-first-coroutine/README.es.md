# `001` Primera corrutina

Muchos programas pasan la mayor parte del tiempo **esperando**: a una web, a una base de datos o a un archivo. El código asíncrono permite que el programa haga otras cosas durante esa espera.

La primera pieza es la **corrutina**, una función que puede pausarse. Se escribe con `async def`:

```py
import asyncio


async def boil_water():
    await asyncio.sleep(2)
    return "Water ready"


print(asyncio.run(boil_water()))
```

- `await` significa "haz una pausa aquí hasta que esto termine".
- `asyncio.sleep(2)` espera 2 segundos. En estos ejercicios ocupa el lugar de una espera real.
- `asyncio.run(...)` inicia la corrutina desde el código normal. Lo escribes una sola vez, al final del programa.

## 📝 Instrucciones:

1. Crea una corrutina llamada `greet` que reciba un `name`.

2. Espera 0.1 segundos con `asyncio.sleep` y después retorna `Hello, ` y el nombre.

3. Al final del programa, imprime el resultado de `greet("Ana")` con `asyncio.run`.

## 📎 Resultado esperado:

```text
Hello, Ana
```

## 💡 Pista:

+ La línea con `asyncio.sleep` necesita un `await` delante.
