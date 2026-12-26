# SPDX-FileCopyrightText: Copyright (c) 2026 Objectionary
# SPDX-License-Identifier: MIT

"""The final batch board should remain visible above the object count."""

from pathlib import Path
import subprocess

executable = Path(__file__).resolve().parents[1] / 'slow_life'
output = subprocess.check_output([
    executable, '--size', '2x3', '--batch', '1', '--sleep', '1',
    '--put', '1x1', '--put', '1x2', '--put', '1x3',
], text=True)
screen = output.rsplit('\033[2J', 1)[-1]
if screen.splitlines().count('|  . o .  |') != 2:
    raise SystemExit(f'Expected the final board to remain visible, got {screen!r}')
