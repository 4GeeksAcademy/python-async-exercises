import asyncio
import importlib.util
import os
from time import perf_counter

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(coroutine):
    """Run a coroutine and return its result and the seconds it took."""
    start = perf_counter()
    result = asyncio.run(coroutine)
    return result, perf_counter() - start


@pytest.mark.it("load_page should return the three results in the same order")
def test_results():
    result, _ = run(load_app().load_page())
    expected = ["profile ready", "messages ready", "photos ready"]
    assert result is not None, "load_page returned None. Did you forget the return statement?"
    assert list(result) == expected, f"Expected {expected}, but it returned {result!r}"


@pytest.mark.it("load_page should ask for the three things at the same time")
def test_time():
    _, seconds = run(load_app().load_page())
    assert seconds < 0.7, f"It took {seconds:.1f} seconds. One after the other they take 0.9, and at the same time, about 0.3"


@pytest.mark.it("load_page should wait for the three things, and fetch should be the same as before")
def test_waits():
    app = load_app()
    _, seconds = run(app.load_page())
    assert seconds > 0.2, f"It took {seconds:.1f} seconds. Don't change the time in fetch"
    result, seconds = run(app.fetch("news"))
    assert result == "news ready" and seconds > 0.2, "Don't change fetch"
