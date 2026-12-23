# `004` Todo a la vez

La página de inicio de una app necesita tres cosas: el perfil, los mensajes y las fotos. Cada una tarda 0.3 segundos en llegar, y el programa espera una antes de pedir la siguiente.

Mientras espera, el programa no hace nada. Puede usar ese tiempo para pedir las otras dos.

`asyncio.gather` inicia varias corrutinas a la vez y las espera a todas. Retorna una lista con sus resultados, **en el mismo orden en que las escribiste**:

```py
results = await asyncio.gather(
    boil_water(),
    toast_bread(),
)
```

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el tiempo. ¿Cuánto tarda y por qué?

2. Cambia `load_page()` para que pida las tres cosas a la vez con `asyncio.gather`.

3. Debe retornar la misma lista, en el mismo orden. No cambies `fetch`.

## 📎 Resultado esperado:

El tiempo puede variar un poco:

```text
['profile ready', 'messages ready', 'photos ready']
0.3 seconds
```

## 💡 Pistas:

+ Dentro de `gather`, llama a las corrutinas sin `await`: `fetch("profile")`.

+ Solo necesitas un `await`, delante de `asyncio.gather`.
