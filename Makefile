SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
PYTHON ?= python3

.PHONY: lint
lint:
	$(PYTHON) -m ruff check --target-version py310 .
	$(PYTHON) tools/check_markdown_links.py
	$(PYTHON) frontier/source-catalog/check_catalog.py
	$(PYTHON) rdim_benchmark.py | diff -u benchmark_results.json -
	$(PYTHON) frontier/zayin_diag.py | diff -u frontier/zayin_results.json -
