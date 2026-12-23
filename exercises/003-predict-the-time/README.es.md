# `003` Predice el tiempo

Antes de escribir código asíncrono tienes que poder responder a esta pregunta: **¿cuánto va a tardar?**

Hay dos reglas:

- Si un `await` va después de otro, los tiempos **se suman**.
- Dentro de `asyncio.gather`, las corrutinas esperan a la vez, así que tarda lo mismo que la **más lenta**:

```py
await asyncio.gather(wait(1), wait(5))  # 5 seconds, not 6
```

## 📝 Instrucciones:

1. **No hagas clic en Run todavía.** Lee `one_by_one`, `together` y `mixed` en `app.py`. No las cambies.

2. Escribe cuántos segundos crees que tarda cada una, en las tres variables que empiezan por `prediction`.

3. Ahora haz clic en **Run** y compara tus predicciones con los tiempos reales.

4. Si alguna es distinta, averigua por qué antes de corregirla.

## 📎 Ejemplo:

Con una función que espera 0.1 segundos dos veces, una después de la otra, la predicción sería `0.2`.

## 💡 Pista:

+ Para `mixed`, calcula primero cuánto tarda el `gather` y después suma la otra espera.
