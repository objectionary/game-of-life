#!/usr/bin/env bash
# SPDX-FileCopyrightText: Copyright (c) 2022 Anton Shatokhin
# SPDX-License-Identifier: MIT

set -euo pipefail

for size in 3x0 0x3 0x0 -1x3 3x-1 -1x-1; do
  if output=$("$@" dataize conway.life -- size "$size" cycle 1 2>&1); then
    echo "Expected an error for size $size" >&2
    exit 1
  fi
  if ! grep -Fq "Grid dimensions must be positive" <<< "$output"; then
    echo "Expected an invalid-dimension error for size $size" >&2
    echo "$output" >&2
    exit 1
  fi
done
