"""
CLI Auto-completion components
"""

from typing import List
from prompt_toolkit.completion import Completer, Completion, PathCompleter


class CommandCompleter(Completer):
    """Auto-complete for CLI commands"""
    
    def __init__(self, commands: List[str]):
        self.commands = commands
    
    def get_completions(self, document, complete_event):
        word = document.get_word_before_cursor()
        for cmd in self.commands:
            if cmd.lower().startswith(word.lower()):
                yield Completion(cmd, start_position=-len(word))


class InteractiveCommandCompleter(Completer):
    """Interactive command completer with rich suggestions"""
    
    def __init__(self):
        self.commands = {
            "refactoring": {
                "description": "Suggest code refactoring opportunities",
                "examples": ["extract method", "simplify conditionals", "reduce complexity"]
            },
            "architecture": {
                "description": "Analyze code architecture and design patterns",
                "examples": ["design patterns", "separation of concerns", "coupling analysis"]
            },
            "performance": {
                "description": "Identify performance bottlenecks and optimizations",
                "examples": ["algorithm complexity", "memory usage", "bottlenecks"]
            },
            "security": {
                "description": "Scan for security vulnerabilities and risks",
                "examples": ["SQL injection", "XSS vulnerabilities", "input validation"]
            },
            "testing": {
                "description": "Suggest testing strategies and coverage improvements",
                "examples": ["unit tests", "integration tests", "test coverage"]
            },
            "documentation": {
                "description": "Analyze and suggest documentation improvements",
                "examples": ["API docs", "code comments", "README updates"]
            },
            "standards": {
                "description": "Check compliance with coding standards and best practices",
                "examples": ["PEP 8", "naming conventions", "code style"]
            },
            "bugs": {
                "description": "Detect potential bugs and error-prone code",
                "examples": ["null pointer", "division by zero", "off-by-one errors"]
            },
            "complexity": {
                "description": "Measure and analyze code complexity",
                "examples": ["cyclomatic complexity", "cognitive load", "maintainability"]
            },
            "dependencies": {
                "description": "Analyze dependencies and suggest optimizations",
                "examples": ["unused imports", "circular dependencies", "version conflicts"]
            }
        }
    
    def get_completions(self, document, complete_event):
        text = document.text
        word = document.get_word_before_cursor()
        
        # Handle slash commands
        if text.startswith('/'):
            for cmd, info in self.commands.items():
                if cmd.startswith(word.lower()):
                    description = info["description"]
                    yield Completion(
                        f"{cmd} - {description}",
                        start_position=-len(word),
                        display_meta=f"Examples: {', '.join(info['examples'][:2])}"
                    )
        else:
            # Regular analysis suggestions
            suggestions = [
                "code quality", "security vulnerabilities", "performance issues",
                "code style", "documentation", "complexity", "bugs",
                "best practices", "refactoring opportunities", "architecture"
            ]
            for suggestion in suggestions:
                if suggestion.lower().startswith(word.lower()):
                    yield Completion(suggestion, start_position=-len(word))


class AnalysisQueryCompleter(Completer):
    """Auto-complete for analysis queries"""
    
    def __init__(self):
        self.suggestions = [
            "code quality", "security vulnerabilities", "performance issues",
            "code style", "documentation", "complexity", "bugs",
            "best practices", "refactoring opportunities", "architecture"
        ]
    
    def get_completions(self, document, complete_event):
        word = document.get_word_before_cursor()
        for suggestion in self.suggestions:
            if suggestion.lower().startswith(word.lower()):
                yield Completion(suggestion, start_position=-len(word))


class FileCompleter(Completer):
    """Enhanced file completer with common patterns"""
    
    def __init__(self):
        self.path_completer = PathCompleter()
    
    def get_completions(self, document, complete_event):
        # First try path completion
        yield from self.path_completer.get_completions(document, complete_event)
        
        # Add common patterns
        word = document.get_word_before_cursor()
        patterns = [
            "test/", "*.py", "*.js", "*.ts", "*.java", "*.cpp", "*.c",
            "main.py", "app.py", "index.js", "package.json"
        ]
        
        for pattern in patterns:
            if pattern.lower().startswith(word.lower()):
                yield Completion(pattern, start_position=-len(word))
