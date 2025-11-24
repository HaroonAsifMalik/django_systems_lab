.PHONY: help format lint check test clean install setup

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

setup: ## Install development dependencies
	pip install -r requirements/local.txt
	pip install isort

format: ## Format code with black and isort
	@echo "Formatting code..."
	black --config pyproject.toml .
	isort --settings-path pyproject.toml . || echo "isort not installed, skipping..."

lint: ## Lint code with flake8
	@echo "Linting code..."
	flake8 --config setup.cfg .

check: ## Run Django checks
	@echo "Running Django checks..."
	python manage.py check
	python manage.py check --deploy

test: ## Run tests
	@echo "Running tests..."
	pytest --cov=config --cov-report=term-missing

migrations: ## Check for missing migrations
	@echo "Checking migrations..."
	python manage.py makemigrations --check --dry-run

verify: format lint check migrations ## Format, lint, and verify code

all: format lint check test ## Run all checks (format, lint, check, test)

clean: ## Clean up Python cache files
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -r {} +
	find . -type d -name ".pytest_cache" -exec rm -r {} +
	find . -type d -name ".coverage" -exec rm -r {} +
	find . -type d -name "htmlcov" -exec rm -r {} +
	@echo "Cleaned up cache files"

install: ## Install all requirements
	pip install -r requirements/base.txt
	pip install -r requirements/local.txt

run: ## Run Django development server
	python manage.py runserver

migrate: ## Run Django migrations
	python manage.py migrate

makemigrations: ## Create Django migrations
	python manage.py makemigrations

shell: ## Open Django shell
	python manage.py shell

