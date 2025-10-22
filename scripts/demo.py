#!/usr/bin/env python3
"""
Demo script for the enhanced code analysis tool
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from src.cli.interface import CodeAnalysisCLI


def main():
    """Run the enhanced code analysis CLI"""
    print("🚀 Starting Enhanced Code Analysis Tool Demo")
    print("=" * 50)
    
    try:
        cli = CodeAnalysisCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\n👋 Demo interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Error running demo: {e}")
        print("\n💡 Make sure you have installed the requirements:")
        print("   make install")


if __name__ == "__main__":
    main()
