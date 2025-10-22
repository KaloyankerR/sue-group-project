#!/usr/bin/env python3
"""
Code Analysis Tool - Main Entry Point
Modular architecture with clean separation of concerns
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))

from src.cli.interface import CodeAnalysisCLI


def main():
    """Main entry point for the code analysis tool"""
    try:
        cli = CodeAnalysisCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Make sure you have installed the requirements:")
        print("   make install")


if __name__ == "__main__":
    main()