<!-- hide -->

# 🐍 Python Async Programming at 4Geeks Academy

> By [@ehiber](https://github.com/ehiber) and [other contributors](https://github.com/4GeeksAcademy/python-async-exercises/graphs/contributors) at [4Geeks Academy](https://4geeks.com/)

_Estas instrucciones también están disponibles en [Español](https://github.com/4GeeksAcademy/python-async-exercises/blob/main/README.es.md) :es:_

<!-- endhide -->

### 10 auto-graded Python exercises

Write programs that do several things while they wait: predict how long they take, set time limits, and cancel or limit the work.

## What will you practice?

| Exercises | What you practice |
| --------- | ----------------- |
| `001-002` | Coroutines, and the forgotten `await` |
| `003-004` | One after another, or all at once with `gather` |
| `005` | Start a task and wait for it later |
| `006-007` | Time limits |
| `008` | Cancel a task |
| `009-010` | Limit how many things happen at the same time |

- **Difficulty:** beginner
- **Duration:** about 5 and a half hours
- **Before you start:** you need functions, lists and loops, and a first look at `async` and `await`.

<!-- hide -->

## One-click installation (recommended)

Open in [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-async-exercises).

> Once VS Code is open, LearnPack should start automatically. If it doesn't, run `learnpack start` in the terminal.

## Local installation

1. Make sure you have [Node.js](https://nodejs.org) 18+ and [Python](https://www.python.org) 3.15+ installed.

2. Install LearnPack, the Python plugin and the testing tools:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 mock
```

3. Clone this repository and start the exercises:

```bash
git clone https://github.com/4GeeksAcademy/python-async-exercises.git
cd python-async-exercises
learnpack start
```

<!-- endhide -->

## How are the exercises organized?

Each exercise folder contains:

1. `README.md` / `README.es.md`: the instructions (English / Spanish).
2. `app.py`: the starter file where you write your solution.
3. `test.py`: the automatic grading tests. You don't need to open it, but you can read it if you are stuck.

Click **Run** to execute your `app.py` and **Test** to grade it.

## Keep practicing

- [Master Python: Functions and Refactoring](https://github.com/4GeeksAcademy/master-python-functions-exercises/blob/main/README.md): to review functions.

## Contributors

Thanks to [every contributor](https://github.com/4GeeksAcademy/python-async-exercises/graphs/contributors). Found a typo or a bug? [Open an issue](https://github.com/4GeeksAcademy/python-async-exercises/issues/new).
