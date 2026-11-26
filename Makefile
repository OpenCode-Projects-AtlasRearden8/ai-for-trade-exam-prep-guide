PYTHON ?= python3

.PHONY: all build test check serve verify clean

all: verify

build:
	$(PYTHON) tools/build_site.py

test:
	$(PYTHON) -m unittest discover -s tests -v

check: build
	$(PYTHON) tools/check_site.py

serve: build
	$(PYTHON) -m http.server 8000 --directory site

verify: build test check

clean:
	rm -rf site __pycache__ tests/__pycache__ tools/__pycache__
