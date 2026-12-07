.PHONY: install run lint clean

install:
	uv sync

run: install
	uv run python -m src

lint:
	uv run flake8 src
	uv run mypy src

clean:
	rm -rf __pycache__ src/__pycache__ .mypy_cache .ruff_cache .pytest_cache
