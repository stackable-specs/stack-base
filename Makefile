.DEFAULT_GOAL := help

.PHONY: help build run check health clean

PYTHON ?= python3

help:
	@echo "Available commands:"
	@echo "  make build   Generate markdown artifacts if needed (no-op for this spec repo)"
	@echo "  make run     Run the project (no-op for this spec repo)"
	@echo "  make check   Validate markdown, internal links, and spec frontmatter"
	@echo "  make health  Show repository statistics"
	@echo "  make clean   Remove generated files"
	@echo "  make help    Show this help"

build:
	@echo "No build artifacts are required for this spec repository."

run:
	@echo "Nothing to run for this spec repository."

check:
	@$(PYTHON) scripts/check.py

health:
	@$(PYTHON) scripts/health.py

clean:
	@rm -rf .stack-base
	@echo "Generated files removed."
