#!/usr/bin/env python3
"""
Demo script showcasing the enhanced CLI features with colors and interactive commands
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from src.cli.interface import CodeAnalysisCLI
from src.core.colors import (
    Colors, colored_print, print_header, print_success, 
    print_warning, print_error, print_info, print_highlight
)


def demo_colors():
    """Demonstrate the color system"""
    print_header("🎨 Color System Demo")
    
    print_success("This is a success message!")
    print_warning("This is a warning message!")
    print_error("This is an error message!")
    print_info("This is an info message!")
    print_highlight("This is a highlighted message!")
    
    colored_print("This is a custom colored message", Colors.HIGHLIGHT)
    
    print()


def demo_interactive_commands():
    """Demonstrate the interactive command system"""
    print_header("🎯 Interactive Commands Demo")
    
    print_info("Available analysis commands:")
    
    commands = {
        "refactoring": "Suggest code refactoring opportunities",
        "architecture": "Analyze code architecture and design patterns", 
        "performance": "Identify performance bottlenecks and optimizations",
        "security": "Scan for security vulnerabilities and risks",
        "testing": "Suggest testing strategies and coverage improvements",
        "documentation": "Analyze and suggest documentation improvements",
        "standards": "Check compliance with coding standards and best practices",
        "bugs": "Detect potential bugs and error-prone code",
        "complexity": "Measure and analyze code complexity",
        "dependencies": "Analyze dependencies and suggest optimizations"
    }
    
    for cmd, desc in commands.items():
        colored_print(f"  /{cmd}", Colors.HEADER)
        colored_print(f"    {desc}", Colors.INFO)
    
    print()
    print_highlight("💡 Usage: Type '/' to see all commands, or '/command_name' to run specific analysis")
    print()


def demo_enhanced_features():
    """Demonstrate enhanced CLI features"""
    print_header("✨ Enhanced CLI Features")
    
    print_success("✅ Color-coded output for better readability")
    print_success("✅ Interactive command suggestions with Tab completion")
    print_success("✅ Rich tables and panels for structured data")
    print_success("✅ Slash commands for quick analysis access")
    print_success("✅ Enhanced file path completion")
    print_success("✅ Better error handling and user feedback")
    
    print()
    print_info("The CLI now supports:")
    print_info("• Type '/' to see available analysis commands")
    print_info("• Tab completion for file paths and analysis types")
    print_info("• Color-coded status messages and results")
    print_info("• Rich formatting for tables and panels")
    print()


def main():
    """Run the enhanced CLI demo"""
    print_header("🚀 Enhanced Code Analysis CLI Demo")
    
    print_info("This demo showcases the new color system and interactive commands")
    print_info("that make the CLI more user-friendly and visually appealing.")
    print()
    
    # Demo the features
    demo_colors()
    demo_interactive_commands()
    demo_enhanced_features()
    
    print_header("🎮 Ready to Use!")
    print_info("Run 'make run' or 'python main.py' to start the enhanced CLI")
    print_info("The new features include:")
    print_info("• Color-coded output for better readability")
    print_info("• Interactive slash commands (type '/' to see options)")
    print_info("• Enhanced auto-completion")
    print_info("• Rich tables and panels for better data presentation")
    print()
    
    # Ask if user wants to run the actual CLI
    try:
        response = input("Would you like to start the enhanced CLI now? (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            print()
            print_success("Starting Enhanced Code Analysis CLI...")
            print()
            
            cli = CodeAnalysisCLI()
            cli.run()
        else:
            print_success("Demo completed! Run 'make run' when ready to use the enhanced CLI.")
    except KeyboardInterrupt:
        print()
        print_info("Demo interrupted by user.")
    except Exception as e:
        print_error(f"Error running demo: {e}")


if __name__ == "__main__":
    main()
