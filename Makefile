
.PHONY: all install test check clean

all: check test

install:
	uv sync

test:
	uv run pytest tests/

check:
	uv run ruff check .
	uv run ty check

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .pytest_cache .ruff_cache .venv .coverage
