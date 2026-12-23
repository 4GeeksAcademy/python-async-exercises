# `002` El await olvidado

Este es el error más común en el código asíncrono. Cuando llamas a una corrutina sin `await`, su código **no se ejecuta**. Solo obtienes un objeto corrutina, como una receta que nadie ha cocinado.

Por eso el programa imprime algo así, en lugar del precio:

```text
Tea: <coroutine object get_price at 0x7f3a...>
```

También verás el aviso `coroutine 'get_price' was never awaited`. Cuando veas uno de esos dos textos, busca un `await` que falta.

## 📝 Instrucciones:

1. Haz clic en **Run** y encuentra los dos textos.

2. Corrige `price_label(product)`. No cambies `get_price`.

## 📎 Resultado esperado:

```text
Tea: 3
Coffee: 4
```

## 💡 Pista:

+ `get_price(product)` crea la corrutina. `await` la ejecuta y te da su resultado.
