# SPDX-FileCopyrightText: Copyright (c) 2022 Anton Shatokhin
# SPDX-License-Identifier: MIT

# @todo #72:30min Drop the --blind option and lint the sources again, once
#  the lints that EO 0.63.2 applies stop failing on the standard objects
#  pulled from objectionary/home, see objectionary/eo#9110 and #9115.
EO := eoc --parser 0.63.6 --home-tag 0.63.6 --blind --no-color --batch

.PHONY: build test clean

all: build

build:
	$(EO) dataize conway.life cycle 0

test:
	$(EO) test --heap 2G
	bash tests/put.sh $(EO) --alone
	bash tests/cycle.sh $(EO) --alone
	bash tests/size.sh $(EO) --alone

clean:
	rm -rf .eoc/
