# SPDX-FileCopyrightText: Copyright (c) 2026 Objectionary
# SPDX-License-Identifier: MIT

"""Check that batch playback waits only between displayed generations."""

from pathlib import Path
import subprocess

executable = str(Path(__file__).resolve().parents[1] / 'fast_life')
base = [executable, '--size', '3x3', '--put', '1x1']
# With zero transitions, even a long inter-generation delay must not be used.
initial = subprocess.run(
    [*base, '--batch', '0', '--sleep', '10000'],
    capture_output=True, text=True, timeout=5, check=True,
)
assert initial.stdout.count('|  ') == 3 and not initial.stderr, initial
# Positive batch mode must still print the initial field and both generations.
played = subprocess.run(
    [*base, '--batch', '2', '--sleep', '0'],
    capture_output=True, text=True, timeout=5, check=True,
)
assert played.stdout.count('|  ') == 9 and not played.stderr, played
