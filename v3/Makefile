# Code Analysis Tool - Makefile
# Clean and organized commands for running the application

.PHONY: help install run demo test clean setup venv deps

# Default target
help:
	@echo "🚀 Code Analysis Tool - Available Commands"
	@echo "=========================================="
	@echo ""
	@echo "Setup Commands:"
	@echo "  make setup     - Complete setup (venv + deps + config)"
	@echo "  make venv      - Create virtual environment"
	@echo "  make install   - Install dependencies"
	@echo "  make deps      - Install dependencies (alias for install)"
	@echo ""
	@echo "Run Commands:"
	@echo "  make run       - Run the main application"
	@echo "  make demo      - Run the enhanced CLI demo"
	@echo "  make test      - Run analysis tests"
	@echo ""
	@echo "Utility Commands:"
	@echo "  make clean     - Clean up generated files"
	@echo "  make help      - Show this help message"
	@echo ""
	@echo "Examples:"
	@echo "  make setup && make run"
	@echo "  make demo"
	@echo "  make test"

# Complete setup
setup: venv install
	@echo "✅ Setup complete! You can now run 'make run'"

# Create virtual environment
venv:
	@echo "🔧 Creating virtual environment..."
	python3 -m venv venv
	@echo "✅ Virtual environment created"

# Install dependencies
install deps:
	@echo "📦 Installing dependencies..."
	./venv/bin/pip install -r requirements.txt
	@echo "✅ Dependencies installed"

# Run main application
run:
	@echo "🚀 Starting Code Analysis Tool..."
	./venv/bin/python main.py

# Run demo
demo:
	@echo "🎮 Starting Enhanced CLI Demo..."
	./venv/bin/python scripts/demo_enhanced_cli.py

# Run tests
test:
	@echo "🧪 Running Analysis Tests..."
	./venv/bin/python scripts/test_analysis.py

# Clean up
clean:
	@echo "🧹 Cleaning up..."
	rm -rf __pycache__/
	rm -rf src/__pycache__/
	rm -rf src/*/__pycache__/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	@echo "✅ Cleanup complete"

# Development commands
dev-install:
	@echo "🔧 Installing development dependencies..."
	./venv/bin/pip install -r requirements.txt
	./venv/bin/pip install pytest black flake8 mypy
	@echo "✅ Development dependencies installed"

# Code quality checks
lint:
	@echo "🔍 Running linters..."
	./venv/bin/flake8 src/ --max-line-length=88 --extend-ignore=E203,W503
	./venv/bin/black --check src/
	@echo "✅ Linting complete"

# Format code
format:
	@echo "🎨 Formatting code..."
	./venv/bin/black src/ --line-length=88
	@echo "✅ Code formatted"

# Type checking
type-check:
	@echo "🔍 Running type checks..."
	./venv/bin/mypy src/ --ignore-missing-imports
	@echo "✅ Type checking complete"

# Full quality check
quality: lint type-check
	@echo "✅ All quality checks passed"

# Quick start for new users
quickstart: setup
	@echo ""
	@echo "🎉 Quick start complete!"
	@echo ""
	@echo "Next steps:"
	@echo "1. Run 'make run' to start the application"
	@echo "2. Run 'make demo' to see the enhanced features"
	@echo "3. Run 'make test' to verify everything works"
	@echo ""
	@echo "For help, run 'make help'"
