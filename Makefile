PYTHON ?= python

.PHONY: test

test:
	$(PYTHON) -m unittest -v
