# SPDX-FileCopyrightText: Copyright (c) 2022 Anton Shatokhin
# SPDX-License-Identifier: MIT

EO := eoc --parser 0.63.6 --home-tag 0.63.6 --no-color --batch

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
