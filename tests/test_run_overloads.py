"""
Type-checks `tests/typing/run_overloads.py` with pyright. Its `assert_type`
calls pin the overload of `Runware.run()` that each kind of params reaches,
which no runtime test can see.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

FIXTURE = Path(__file__).parent / "typing" / "run_overloads.py"


def test_run_overloads_narrow_the_result_for_every_kind_of_params() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "pyright", "--pythonpath", sys.executable, str(FIXTURE)],
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
