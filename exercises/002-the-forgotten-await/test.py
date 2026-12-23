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


@pytest.mark.it("price_label should return the product and its price")
def test_price_label():
    price_label = get_function("price_label")
    for product, price in [("Tea", 3), ("Juice", 5)]:
        result, _ = run(price_label(product))
        assert "coroutine object" not in str(result), "The text has a coroutine object. There is an await missing before get_price"
        assert result == f"{product}: {price}", f"Expected '{product}: {price}', but it returned {result!r}"


@pytest.mark.it("The program should print the prices of the tea and the coffee")
def test_output(capsys):
    load_app()
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    assert lines == ["Tea: 3", "Coffee: 4"], f"Expected ['Tea: 3', 'Coffee: 4'], but the program printed {lines}"


@pytest.mark.it("get_price should be the same as before")
def test_get_price():
    result, seconds = run(get_function("get_price")("Coffee"))
    assert result == 4 and seconds > 0.07, "Don't change get_price: fix the function that calls it"
