# Code Analysis Tool (v3) - Clean Architecture

A sophisticated code analysis tool with self-hosted LLM integration, team policy compliance, and enhanced CLI with auto-completion features. Now with a clean, modular architecture.

## 🏗️ Architecture

The project is now organized into clean, modular components:

```
v3/
├── src/                    # Source code (modular)
│   ├── core/              # Core business logic
│   │   ├── agent.py       # Analysis agent
│   │   ├── colors.py      # Color utilities
│   │   └── team_policy.py # Policy management
│   ├── cli/               # CLI components
│   │   ├── completers.py  # Auto-completion
│   │   └── interface.py   # Main CLI interface
│   ├── llm/               # LLM integration
│   │   └── ollama_client.py
│   └── mcp/               # MCP server
│       └── server.py
├── scripts/               # Demo and test scripts
│   ├── demo.py
│   ├── demo_enhanced_cli.py
│   └── test_analysis.py
├── config/                # Configuration files
│   └── team-policy.json
├── test/                  # Test files
│   └── basic_calculator_with_bugs.py
├── main.py               # Main entry point
├── Makefile             # Build and run commands
├── requirements.txt     # Dependencies
└── README.md           # This file
```

## 🚀 Quick Start

### 1. Setup (One Command)

```bash
make setup
```

This will:
- Create a virtual environment
- Install all dependencies
- Set up configuration files

### 2. Run the Application

```bash
make run
```

### 3. Try the Demo

```bash
make demo
```

## 📋 Available Commands

| Command | Description |
|---------|-------------|
| `make help` | Show all available commands |
| `make setup` | Complete setup (venv + deps + config) |
| `make run` | Run the main application |
| `make demo` | Run the enhanced CLI demo |
| `make test` | Run analysis tests |
| `make clean` | Clean up generated files |

## 🎯 Features

- **Clean Modular Architecture**: Separated concerns with clear module boundaries
- **Enhanced CLI with Auto-completion**: Intelligent suggestions for commands, file paths, and analysis queries
- **Color-coded Output**: Visual distinction between important and less important information
- **Interactive Slash Commands**: Type `/` to see available analysis options
- **Rich Tables and Panels**: Beautiful formatting for structured data display
- **Self-hosted LLM Integration**: Uses Ollama for privacy-preserving code analysis
- **Fallback Responses**: Works even without Ollama using rule-based analysis
- **Team Policy Compliance**: Configurable code standards and quality checks
- **MCP Server Architecture**: Modular tool-based analysis system

## 🔧 Development

### Code Quality

```bash
make quality    # Run all quality checks
make lint       # Run linters
make format     # Format code
make type-check # Type checking
```

### Development Setup

```bash
make dev-install  # Install development dependencies
```

## 📊 Usage Examples

### Interactive CLI

```bash
make run
```

**Enhanced Features:**
- **Tab completion** for file paths and analysis queries
- **Interactive slash commands**: Type `/` to see available analysis options
- **Color-coded output**: Visual distinction between success, warnings, errors, and info
- **Rich tables and panels**: Beautiful formatting for structured data

### Demo Enhanced Features

```bash
make demo
```

### Test Analysis

```bash
make test
```

## 🎨 Interactive Commands

Type `/` to see all available analysis commands:

- `/refactoring` - Suggest code refactoring opportunities
- `/architecture` - Analyze code architecture and design patterns
- `/performance` - Identify performance bottlenecks and optimizations
- `/security` - Scan for security vulnerabilities and risks
- `/testing` - Suggest testing strategies and coverage improvements
- `/documentation` - Analyze and suggest documentation improvements
- `/standards` - Check compliance with coding standards and best practices
- `/bugs` - Detect potential bugs and error-prone code
- `/complexity` - Measure and analyze code complexity
- `/dependencies` - Analyze dependencies and suggest optimizations

## ⚙️ Configuration

### Team Policy

The tool uses `config/team-policy.json` for configuration:

```json
{
  "max_file_lines": 300,
  "max_function_lines": 50,
  "naming_convention": "snake_case",
  "required_docstrings": true,
  "max_cyclomatic_complexity": 10,
  "required_type_hints": true,
  "indent_size": 4,
  "max_line_length": 88
}
```

## 🔍 Troubleshooting

### Ollama Not Available

The tool gracefully handles missing Ollama:
- Uses rule-based fallback responses
- Provides detailed analysis without LLM
- All features work except LLM synthesis

### Common Issues

1. **Import Errors**: Make sure virtual environment is activated
2. **File Not Found**: Check file paths are relative to v3/ directory
3. **Permission Errors**: Ensure read access to target files

## 🎨 CLI Enhancements

The enhanced CLI provides:
- **Tab completion** for all inputs
- **Smart suggestions** based on context
- **Color-coded output** with visual distinction between message types
- **Interactive slash commands** for quick access to analysis types
- **Rich tables and panels** for structured data display
- **Pattern recognition** for file types

### Color System

- 🟢 **Green**: Success messages and positive results
- 🟡 **Yellow**: Warnings and cautionary information
- 🔴 **Red**: Errors and critical issues
- 🔵 **Blue**: Information and general messages
- 🟣 **Magenta**: Highlights and important notices
- ⚪ **Dim**: Muted information and secondary details

## 🔮 Future Enhancements

- Integration with more LLM providers
- Advanced code pattern recognition
- Real-time analysis during development
- Integration with popular IDEs
- Custom analysis rules and patterns

## 📝 License

This is a prototype for educational purposes.