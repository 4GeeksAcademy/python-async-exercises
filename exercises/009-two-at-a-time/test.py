import asyncio
import importlib.util
import os
from time import perf_counter

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app(monkeypatch):
    """Load the student's app.py as a fresh module, without running its last line.

    A semaphore created outside the functions only works with one asyncio.run, the one of the test.
    """
    monkeypatch.setattr(asyncio, "run", lambda coroutine: coroutine.close())
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.undo()
    return module


def run(coroutine):
    """Run a coroutine and return its result and the seconds it took."""
    start = perf_counter()
    result = asyncio.run(coroutine)
    return result, perf_counter() - start


NAMES = ["A", "B", "C", "D", "E", "F"]


def run_and_count(names, monkeypatch):
    """Run send_all with a send_email that counts how many emails are active at the same time."""
    app = load_app(monkeypatch)
    active = 0
    most_active = 0

    async def counted_send_email(name):
        nonlocal active, most_active
        active += 1
        most_active = max(most_active, active)
        await asyncio.sleep(0.05)
        active -= 1
        return f"Sent to {name}"

    app.send_email = counted_send_email
    result, _ = run(app.send_all(names))
    return result, most_active


@pytest.mark.it("There should never be more than 2 emails at the same time")
def test_limit(monkeypatch):
    _, most_active = run_and_count(NAMES, monkeypatch)
    assert most_active <= 2, f"There were {most_active} emails at the same time"


@pytest.mark.it("There should be 2 emails at the same time, not only 1")
def test_not_one_by_one(monkeypatch):
    _, most_active = run_and_count(NAMES, monkeypatch)
    assert most_active >= 2, "The emails are sent one by one. Use gather and a semaphore of 2"


@pytest.mark.it("send_all should return all the results in the same order")
def test_results(monkeypatch):
    result, _ = run_and_count(NAMES, monkeypatch)
    assert list(result or []) == [f"Sent to {name}" for name in NAMES], f"It returned {result!r}"


@pytest.mark.it("send_all should work with no names and when it is called twice")
def test_other_cases(monkeypatch):
    assert list(run_and_count([], monkeypatch)[0]) == []
    assert list(run_and_count(["A"], monkeypatch)[0]) == ["Sent to A"]
