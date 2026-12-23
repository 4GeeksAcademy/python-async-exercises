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


@pytest.mark.it("get_weather should return 'Sunny' when the service answers in time")
def test_fast_answer():
    result, _ = run(load_app().get_weather(0.01))
    assert result == "Sunny", f"Expected 'Sunny', but it returned {result!r}"


@pytest.mark.it("get_weather should return the message when the service takes 2 seconds")
def test_slow_answer():
    result, _ = run(load_app().get_weather(2))
    assert result == "No answer. Try again later", f"Expected 'No answer. Try again later', but it returned {result!r}"


@pytest.mark.it("get_weather should wait about 0.2 seconds, not more")
def test_time():
    _, seconds = run(load_app().get_weather(2))
    assert seconds < 1, f"It waited {seconds:.1f} seconds. The timeout should stop it after 0.2"
    assert seconds > 0.12, f"It waited only {seconds:.2f} seconds. The timeout should be 0.2"
