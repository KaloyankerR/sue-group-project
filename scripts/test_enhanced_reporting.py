#!/usr/bin/env python3
"""
Test script to demonstrate enhanced reporting capabilities
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from src.core.team_policy import TeamPolicy
from src.llm.ollama_client import OllamaLLMClient
from src.mcp.server import CodeAnalysisMCPServer
from src.core.agent import CodeAnalysisAgent

def test_enhanced_reporting():
    """Test the enhanced reporting features"""
    print("🧪 Testing Enhanced Reporting Features")
    print("=" * 50)
    
    # Initialize components
    team_policy = TeamPolicy.load_from_file()
    llm_client = OllamaLLMClient()
    mcp_server = CodeAnalysisMCPServer(team_policy)
    agent = CodeAnalysisAgent(mcp_server, llm_client)
    
    # Test file path
    test_file = "../test/code_quality_issues.py"
    
    print(f"📁 Testing with file: {test_file}")
    print()
    
    # Test the enhanced linter
    print("🔍 Testing Enhanced Linter...")
    linter_result = mcp_server.run_linter(test_file)
    
    if linter_result["success"]:
        print("✅ Linter Results:")
        print(f"   File: {linter_result['filepath']}")
        print(f"   Total Issues: {linter_result['summary']['total_issues']}")
        print(f"   Errors: {linter_result['summary']['errors']}")
        print(f"   Warnings: {linter_result['summary']['warnings']}")
        print(f"   Info: {linter_result['summary']['info']}")
        print()
        
        print("📋 Detailed Issues:")
        for i, issue in enumerate(linter_result["issues"], 1):
            print(f"   {i}. Line {issue['line']}: [{issue['severity'].upper()}] {issue['message']}")
            print(f"      Rule: {issue['rule']}")
            print(f"      Code: {issue['code_snippet']}")
            if 'code_context' in issue:
                print(f"      Context:")
                for line in issue['code_context'].split('\n'):
                    print(f"        {line}")
            print(f"      Suggestion: {issue['suggestion']}")
            print()
    else:
        print(f"❌ Linter failed: {linter_result['error']}")
    
    print("🤖 Testing Enhanced Agent Analysis...")
    print("-" * 30)
    
    # Test agent analysis
    response = agent.run("code quality analysis", test_file)
    print("📊 Agent Response:")
    print(response)
    print()
    
    print("✅ Enhanced reporting test completed!")

if __name__ == "__main__":
    test_enhanced_reporting()
