import asyncio
import importlib.util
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


def check_page(services, expected):
    result, seconds = run(get_function("load_page")(services))
    assert result is not None, "load_page returned None. Did you forget the return statement?"
    assert list(result) == expected, f"Expected {expected}, but it returned {list(result)}"
    return seconds


@pytest.mark.it("The slow service should not lose the answers of the others")
def test_one_slow():
    check_page([("news", 0.01), ("weather", 2), ("music", 0.02)], ["news ready", "weather: no answer", "music ready"])


@pytest.mark.it("load_page should work when all the services answer in time")
def test_all_fast():
    check_page([("music", 0.03), ("news", 0.01)], ["music ready", "news ready"])


@pytest.mark.it("load_page should ask the services at the same time, also when all of them are slow")
def test_all_slow():
    services = [(f"service {number}", 2) for number in range(6)]
    seconds = check_page(services, [f"service {number}: no answer" for number in range(6)])
    assert seconds > 0.12, f"It waited only {seconds:.2f} seconds. The timeout should be 0.2"
    assert seconds < 0.9, f"It took {seconds:.1f} seconds. Keep gather, so all of them wait at the same time"
