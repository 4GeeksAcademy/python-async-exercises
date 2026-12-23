import asyncio
import importlib.util
import inspect
import os
import sys
from time import perf_counter

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


def run(coroutine):
    """Run a coroutine and return its result and the seconds it took."""
    start = perf_counter()
    result = asyncio.run(coroutine)
    return result, perf_counter() - start


@pytest.mark.it("greet should be a coroutine, created with async def")
def test_is_coroutine():
    assert inspect.iscoroutinefunction(get_function("greet")), "Write async def greet(name):"


@pytest.mark.it("greet should return Hello and the name")
def test_result():
    greet = get_function("greet")
    for name in ["Ana", "Luis"]:
        result, _ = run(greet(name))
        assert result == f"Hello, {name}", f"greet({name!r}) should return 'Hello, {name}', but it returned {result!r}"


@pytest.mark.it("greet should wait for 0.1 seconds")
def test_waits():
    _, seconds = run(get_function("greet")("Ana"))
    assert seconds > 0.07, "greet doesn't wait. Did you write await before asyncio.sleep(0.1)?"
    assert seconds < 0.9, f"greet took {seconds:.1f} seconds. It should wait for 0.1"


@pytest.mark.it("The program should print: Hello, Ana")
def test_output(capsys):
    load_app()
    output = capsys.readouterr().out.strip()
    assert output == "Hello, Ana", f"Expected 'Hello, Ana', but the program printed {output!r}"
