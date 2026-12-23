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


@pytest.mark.it("download_and_cancel should cancel a slow download")
def test_slow_download(capsys):
    app = load_app()
    capsys.readouterr()
    result, seconds = run(app.download_and_cancel(3))
    assert result == "Download cancelled", f"Expected 'Download cancelled', but it returned {result!r}"
    assert seconds < 1.5, f"It took {seconds:.1f} seconds. It should not wait for the download"
    lines = capsys.readouterr().out.split()
    assert lines == ["Start"], f"The download should start and never end, but the program printed {lines}"


@pytest.mark.it("download_and_cancel should return the result if the download had already finished")
def test_fast_download():
    result, seconds = run(load_app().download_and_cancel(0.01))
    assert result == "Download ready", f"Expected 'Download ready', but it returned {result!r}. Cancel after the wait of 0.2 seconds"
    assert seconds > 0.12, "Don't change the wait of 0.2 seconds"


@pytest.mark.it("The program should print the five lines of the example")
def test_output(capsys):
    load_app()
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    expected = ["Start", "End", "Download ready", "Start", "Download cancelled"]
    assert lines == expected, f"Expected {expected}, but the program printed {lines}"
