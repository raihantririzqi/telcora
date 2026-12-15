UV ?= uv
CARGO ?= cargo
API_MANIFEST := api/Cargo.toml

.PHONY: install test lint format check clean api-build api-run api-test api-lint api-format

install:
	$(UV) sync --locked --group dev
	$(UV) run --locked pre-commit install

test:
	$(UV) run --locked pytest

lint:
	$(UV) run --locked ruff check .

format:
	$(UV) run --locked ruff format .

check: lint
	$(UV) run --locked ruff format --check .
	$(UV) run --locked pytest
	$(CARGO) check --locked --manifest-path $(API_MANIFEST)
	$(CARGO) fmt --manifest-path $(API_MANIFEST) -- --check
	$(CARGO) clippy --locked --manifest-path $(API_MANIFEST) --all-targets -- -D warnings
	$(CARGO) test --locked --manifest-path $(API_MANIFEST)

api-build:
	$(CARGO) build --locked --manifest-path $(API_MANIFEST)

api-run:
	$(CARGO) run --locked --manifest-path $(API_MANIFEST)

api-test:
	$(CARGO) test --locked --manifest-path $(API_MANIFEST)

api-lint:
	$(CARGO) check --locked --manifest-path $(API_MANIFEST)
	$(CARGO) fmt --manifest-path $(API_MANIFEST) -- --check
	$(CARGO) clippy --locked --manifest-path $(API_MANIFEST) --all-targets -- -D warnings

api-format:
	$(CARGO) fmt --manifest-path $(API_MANIFEST)

clean:
	rm -rf .pytest_cache .ruff_cache build dist
	find src tests -type d -name __pycache__ -prune -exec rm -rf {} +
	$(CARGO) clean --manifest-path $(API_MANIFEST)
