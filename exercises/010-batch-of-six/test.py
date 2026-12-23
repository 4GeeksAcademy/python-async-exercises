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


def check_prediction(name, expected):
    prediction = getattr(load_app(), name, None)
    assert isinstance(prediction, (int, float)) and prediction != 0, f"Write a number of seconds in {name}"
    assert abs(prediction - expected) < 0.05, (
        f"{name} is not correct: it doesn't take {prediction} seconds. Count the groups, and multiply them by 0.2"
    )


def run_and_count(photos, limit, delays=None):
    """Run resize_all with a resize that counts how many photos are active at the same time."""
    app = load_app()
    active = 0
    most_active = 0

    async def counted_resize(photo):
        nonlocal active, most_active
        active += 1
        most_active = max(most_active, active)
        await asyncio.sleep((delays or {}).get(photo, 0.03))
        active -= 1
        return f"{photo} small"

    app.resize = counted_resize
    result, _ = run(app.resize_all(photos, limit))
    assert result is not None, "resize_all returned None. Did you forget the return statement?"
    return list(result), most_active


@pytest.mark.it("prediction_limit_2 should be correct")
def test_prediction_limit_2():
    check_prediction("prediction_limit_2", 0.6)


@pytest.mark.it("prediction_limit_3 should be correct")
def test_prediction_limit_3():
    check_prediction("prediction_limit_3", 0.4)


@pytest.mark.it("There should be as many photos at the same time as the limit, and never more")
def test_limit():
    for limit in [1, 2, 3, 5]:
        _, most_active = run_and_count(list("ABCDEF"), limit)
        assert most_active <= limit, f"With a limit of {limit}, there were {most_active} photos at the same time"
        assert most_active == limit, f"With a limit of {limit}, there were only {most_active} photo(s) at the same time"


@pytest.mark.it("The results should have the order of the photos, even if one takes longer")
def test_order():
    result, _ = run_and_count(list("ABCDEF"), 3, delays={"A": 0.15, "D": 0.1})
    expected = [f"{photo} small" for photo in "ABCDEF"]
    assert result == expected, f"Expected {expected}, but it returned {result}"


@pytest.mark.it("resize_all should work with fewer photos than the limit and with no photos")
def test_few_photos():
    assert run_and_count(["A"], 3)[0] == ["A small"], "It should work with one photo"
    assert run_and_count([], 3)[0] == [], "Without photos, it should return an empty list"
