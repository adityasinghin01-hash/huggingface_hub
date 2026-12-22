import subprocess
import sys


def test_no_logging_error_when_imported_without_stderr():
    """Importing without a console (`sys.stderr` is None) must not leave a handler that fails on every message."""
    code = """
import io, sys

sys.stderr = None  # what `pythonw` and PyInstaller `--noconsole` do
from huggingface_hub.utils import logging

sys.stderr = io.StringIO()  # GUI apps often redirect stderr later on
logging.get_logger("huggingface_hub.test").warning("hello")
print(sys.stderr.getvalue())
"""
    output = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout
    assert "Logging error" not in output
    assert "hello" in output
