.PHONY: setup test run run-ahf vendor
setup:
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/pip install -e .
test:
	.venv/bin/python -m pytest -q tests
run:
	.venv/bin/tradelab run
run-ahf:
	.venv/bin/tradelab run --ahf
vendor:
	./scripts/setup_vendor.sh
