.PHONY: check lint typecheck

check: lint typecheck

lint:
	ruff check src tests

typecheck:
	mypy src
.PHONY: measure-responsibility


measure-responsibility:
	python src/usecases/measure_responsibility.py --zip tool_logs.zip
