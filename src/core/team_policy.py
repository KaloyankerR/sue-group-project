"""
Team Policy Configuration
"""

import json
import os
from typing import Dict
from dataclasses import dataclass


@dataclass
class TeamPolicy:
    """Defines team/developer preferences and code standards"""
    max_file_lines: int = 300
    max_function_lines: int = 50
    naming_convention: str = "snake_case"  # snake_case, camelCase, PascalCase
    required_docstrings: bool = True
    max_cyclomatic_complexity: int = 10
    required_type_hints: bool = True
    indent_size: int = 4
    max_line_length: int = 88
    
    def to_dict(self) -> Dict:
        return {
            "max_file_lines": self.max_file_lines,
            "max_function_lines": self.max_function_lines,
            "naming_convention": self.naming_convention,
            "required_docstrings": self.required_docstrings,
            "max_cyclomatic_complexity": self.max_cyclomatic_complexity,
            "required_type_hints": self.required_type_hints,
            "indent_size": self.indent_size,
            "max_line_length": self.max_line_length,
        }
    
    @classmethod
    def load_from_file(cls, filepath: str = "config/team-policy.json"):
        """Load policy from JSON file"""
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                data = json.load(f)
            return cls(**data)
        return cls()  # Return defaults if no file exists
    
    def save_to_file(self, filepath: str = "config/team-policy.json"):
        """Save policy to JSON file"""
        # Ensure config directory exists
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)
        print(f"✓ Team policy saved to {filepath}")
