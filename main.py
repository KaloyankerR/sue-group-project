#!/usr/bin/env python3
"""
Code Analysis Tool - Main Entry Point
Modular architecture with clean separation of concerns
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'))

# Architecture Issue: Tight coupling - importing everything directly
from src.cli.interface import CodeAnalysisCLI
from src.core.agent import CodeAnalysisAgent
from src.mcp.server import CodeAnalysisMCPServer
from src.llm.ollama_client import OllamaLLMClient
from src.api.user_service import UserService
from src.utils.data_processor import DataProcessor
from src.features.analytics import AnalyticsTracker

# Architecture Issue: Violation of Single Responsibility Principle
# main() now handles CLI, agent setup, user service, data processing, and analytics
def main():
    """Main entry point for the code analysis tool - NOW DOES TOO MUCH"""
    try:
        # Architecture Issue: Creating dependencies directly instead of dependency injection
        mcp_server = CodeAnalysisMCPServer()
        llm_client = OllamaLLMClient()
        agent = CodeAnalysisAgent(mcp_server, llm_client)
        
        # Architecture Issue: Tight coupling - creating services directly in main
        user_service = UserService()
        data_processor = DataProcessor()
        analytics = AnalyticsTracker()
        
        # Architecture Issue: Mixing concerns - CLI, business logic, and services all together
        cli = CodeAnalysisCLI()
        
        # Architecture Issue: Circular dependency risk - agent might need cli, cli needs agent
        cli.agent = agent  # Tight coupling
        cli.user_service = user_service  # More tight coupling
        cli.data_processor = data_processor  # Even more coupling
        cli.analytics = analytics  # Excessive coupling
        
        # Architecture Issue: Doing too much in main - should delegate
        analytics.track_event("application_start", {"version": "1.0"})
        user_service.log_sensitive_data({"startup": True})
        data_processor.process_users_with_n_plus_one([1, 2, 3])
        
        cli.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Make sure you have installed the requirements:")
        print("   make install")


if __name__ == "__main__":
    main()