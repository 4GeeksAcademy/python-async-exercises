# `010` Un lote de seis

Es hora de juntarlo todo. Un programa tiene que reducir 6 fotos en un servicio y cada una tarda 0.2 segundos. Ahora lo hace una por una, así que tarda 1.2 segundos.

El servicio acepta varias fotos a la vez, pero el límite depende de lo que pagas: 2, 3 o más. Por eso el límite es un **parámetro**.

Con un límite de 2, las fotos van en grupos: 2, después 2 y después 2.

## 📝 Instrucciones:

1. **Antes de escribir código**, predice cuántos segundos tardarán las 6 fotos con un límite de 2 y con un límite de 3. Escríbelo en `prediction_limit_2` y `prediction_limit_3`.

2. Cambia `resize_all(photos, limit)` para que nunca haya más de `limit` fotos a la vez, y nunca menos si hay fotos esperando.

3. Retorna una lista con todos los resultados, en el mismo orden que `photos`. No cambies `resize`.

4. Haz clic en **Run** y compara los tiempos reales con tus predicciones.

## 📎 Resultado esperado:

La lista tiene las 6 fotos en el mismo orden, con los dos límites:

```text
['A small', 'B small', 'C small', 'D small', 'E small', 'F small']
```

## 💡 Pistas:

+ Para cada predicción: ¿cuántos grupos hay y cuánto tarda cada uno?

+ Necesitas las mismas piezas que en el ejercicio anterior: un `asyncio.Semaphore`, una corrutina que lo use con `async with` y `gather`.

+ `asyncio.gather(*[...])` recibe una lista de corrutinas y mantiene su orden.
