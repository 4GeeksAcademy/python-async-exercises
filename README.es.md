<!-- hide -->

# 🐍 Programación asíncrona en Python en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-async-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-async-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 10 ejercicios autocorregidos de Python

Escribe programas que hacen varias cosas mientras esperan: predice cuánto tardan, pon límites de tiempo y cancela o limita el trabajo.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-002` | Corrutinas, y el `await` olvidado |
| `003-004` | Una después de otra, o todas a la vez con `gather` |
| `005` | Iniciar una tarea y esperarla después |
| `006-007` | Límites de tiempo |
| `008` | Cancelar una tarea |
| `009-010` | Limitar cuántas cosas ocurren a la vez |

- **Dificultad:** principiante
- **Duración:** unas 5 horas y media
- **Antes de empezar:** necesitas funciones, listas y bucles, y un primer contacto con `async` y `await`.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-async-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-async-exercises.git
cd python-async-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español).
2. `app.py`: el archivo inicial donde escribes tu solución.
3. `test.py`: los tests de evaluación automática. No necesitas abrirlo, pero puedes leerlo si te atascas.

Haz clic en **Run** para ejecutar tu `app.py` y en **Test** para evaluarlo.

## Sigue practicando

- [Master Python: Funciones y refactorización](https://github.com/4GeeksAcademy/master-python-functions-exercises/blob/main/README.es.md): para repasar funciones.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-async-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-async-exercises/issues/new).
