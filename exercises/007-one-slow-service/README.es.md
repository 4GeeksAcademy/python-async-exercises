# `007` Un servicio lento

La página de inicio pregunta a tres servicios a la vez. El del tiempo va lento hoy y, por su culpa, la página no muestra **nada**: las noticias y la música llegaron a tiempo, pero también se pierden.

El problema es dónde está el timeout. Ahora hay uno para todos, así que cuando se acaba el tiempo Python cancela el `gather` completo. Si cada servicio tiene **su propio** timeout, solo falla el lento.

Como en el ejercicio del límite de dos décimas, `try` y `except` ya están escritos. Solo tienes que moverlos.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado.

2. Mueve el timeout de 0.2 segundos de `load_page` a `ask`. Si un servicio no responde a tiempo, `ask` retorna su nombre y `: no answer`, como `weather: no answer`.

3. `load_page` retorna los resultados de todos los servicios, en el mismo orden. No cambies `call_service`.

## 📎 Resultado esperado:

```text
['news ready', 'weather: no answer', 'music ready']
```

## 💡 Pistas:

+ En `load_page` solo queda la línea con `gather`.

+ `gather(*[...])` le da a `gather` cada elemento de la lista por separado, como si los hubieras escrito uno por uno.
