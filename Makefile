install:
	poetry install

brain-games:
	poetry run brain-games

lint:
	poetry run ruff check .

test:
	poetry run pytest

selfcheck:
	poetry check

check: selfcheck lint test

build: check
	poetry build

.PHONY: install brain-games lint test selfcheck check build