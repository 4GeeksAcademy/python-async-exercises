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


def check_prediction(name, expected, hint):
    prediction = getattr(load_app(), name, None)
    assert isinstance(prediction, (int, float)) and prediction != 0, f"Write a number of seconds in {name}"
    assert abs(prediction - expected) < 0.05, f"{name} is not correct: it doesn't take {prediction} seconds. {hint}"


@pytest.mark.it("prediction_before should be correct")
def test_prediction_before():
    check_prediction("prediction_before", 0.5, "Before the change, the table waits until the bread is ready")


@pytest.mark.it("prediction_after should be correct")
def test_prediction_after():
    check_prediction("prediction_after", 0.3, "The two things happen at the same time. Which one finishes last?")


@pytest.mark.it("make_dinner should return the same list as before")
def test_result():
    result, _ = run(get_function("make_dinner")())
    assert result is not None, "make_dinner returned None. Did you forget the return statement?"
    assert list(result) == ["Table ready", "Bread ready"], f"Expected ['Table ready', 'Bread ready'], but it returned {result!r}"


@pytest.mark.it("The bread should be in the oven while you set the table")
def test_at_the_same_time():
    app = load_app()
    events = []

    async def counted_bake_bread():
        events.append("bread starts")
        await asyncio.sleep(0.1)
        events.append("bread ends")
        return "Bread ready"

    async def counted_set_table():
        events.append("table starts")
        await asyncio.sleep(0.1)
        events.append("table ends")
        return "Table ready"

    app.bake_bread, app.set_table = counted_bake_bread, counted_set_table
    run(app.make_dinner())
    assert len(events) == 4, f"The bread and the table should start and end once, but this happened: {events}"
    assert set(events[:2]) == {"bread starts", "table starts"}, (
        f"One thing starts when the other one ends: {events}. Create the task before setting the table, and wait for it after"
    )
