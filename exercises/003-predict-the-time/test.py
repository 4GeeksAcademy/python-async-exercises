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


def run(coroutine):
    """Run a coroutine and return its result and the seconds it took."""
    start = perf_counter()
    result = asyncio.run(coroutine)
    return result, perf_counter() - start


def check_prediction(name, expected, hint):
    app = load_app()
    prediction = getattr(app, f"prediction_{name}", None)
    assert isinstance(prediction, (int, float)), f"Write a number of seconds in prediction_{name}"
    assert prediction != 0, f"Write your prediction in prediction_{name}"
    assert abs(prediction - expected) < 0.05, f"{name} doesn't take {prediction} seconds. {hint}"


@pytest.mark.it("prediction_one_by_one should be correct")
def test_one_by_one():
    check_prediction("one_by_one", 0.5, "One wait starts when the previous one finishes")


@pytest.mark.it("prediction_together should be correct")
def test_together():
    check_prediction("together", 0.3, "The two waits happen at the same time. Which one finishes last?")


@pytest.mark.it("prediction_mixed should be correct")
def test_mixed():
    check_prediction("mixed", 0.4, "First there is one wait, and when it finishes, the gather starts")


@pytest.mark.it("The three functions should be the same as before")
def test_functions_are_the_same():
    app = load_app()
    calls = []

    async def counted_wait(seconds):
        calls.append(seconds)

    app.wait = counted_wait
    for name, expected in [("one_by_one", [0.3, 0.2]), ("together", [0.3, 0.2]), ("mixed", [0.1, 0.3, 0.2, 0.1])]:
        calls.clear()
        run(getattr(app, name)())
        assert calls == expected, f"Don't change {name}: only write the predictions"
