

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = str(ROOT / "vcd-reviewer.py")
SAMPLE = str(ROOT / "examples" / "sample.vcd")


def run(*args):
    """Run vcd-reviewer.py with the given options and return the result."""
    return subprocess.run([sys.executable, SCRIPT, *args],
                          capture_output=True, text=True)


def test_version_option_prints_a_version():
    result = run("--version")
    assert result.returncode == 0
    assert "vcdreviewer" in result.stdout


def test_missing_file_gives_a_friendly_error():
    result = run("-l", "this-file-does-not-exist.vcd")
    assert result.returncode != 0
    assert "cannot read file" in result.stderr


def test_sample_file_produces_a_report():
    result = run("-l", SAMPLE)
    assert result.returncode == 0
    assert "Summary:" in result.stdout
    assert "tb.clk" in result.stdout
