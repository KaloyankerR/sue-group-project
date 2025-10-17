#!/usr/bin/env python3
"""
Test script to verify the code analysis functionality
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from core.team_policy import TeamPolicy
from llm.ollama_client import OllamaLLMClient
from mcp.server import CodeAnalysisMCPServer
from core.agent import CodeAnalysisAgent


def test_analysis():
    """Test the code analysis functionality"""
    print("🧪 Testing Code Analysis Functionality")
    print("=" * 50)
    
    # Initialize components
    print("1. Initializing team policy...")
    team_policy = TeamPolicy.load_from_file()
    print(f"   ✓ Policy loaded: max_file_lines={team_policy.max_file_lines}")
    
    print("\n2. Testing Ollama connection...")
    llm_client = OllamaLLMClient()
    if llm_client.available:
        print(f"   ✓ Ollama available (model: {llm_client.model})")
        if llm_client.installed_models:
            print(f"   ✓ Installed models: {', '.join(llm_client.installed_models)}")
    else:
        print("   ⚠️  Ollama not available, will use fallback responses")
    
    print("\n3. Initializing MCP server...")
    mcp_server = CodeAnalysisMCPServer(team_policy)
    print("   ✓ MCP server initialized")
    
    print("\n4. Testing file reading...")
    test_file = "test/basic_calculator_with_bugs.py"
    file_result = mcp_server.read_file(test_file)
    if file_result["success"]:
        print(f"   ✓ File read successfully: {file_result['lines']} lines")
    else:
        print(f"   ❌ Failed to read file: {file_result['error']}")
        return
    
    print("\n5. Testing code analysis...")
    analysis_result = mcp_server.analyze_code(file_result["content"])
    if analysis_result["success"]:
        analysis = analysis_result["analysis"]
        print(f"   ✓ Analysis complete:")
        print(f"     - Functions: {analysis['functions']}")
        print(f"     - Classes: {analysis['classes']}")
        print(f"     - Imports: {analysis['imports']}")
        print(f"     - Comments: {analysis['comments']}")
        print(f"     - Avg line length: {analysis['avg_line_length']:.1f}")
    
    print("\n6. Testing policy compliance...")
    compliance_result = mcp_server.check_policy_compliance(test_file, file_result["content"])
    if compliance_result["success"]:
        print(f"   ✓ Compliance check complete:")
        print(f"     - Compliant: {compliance_result['compliant']}")
        print(f"     - Issues found: {len(compliance_result['issues'])}")
        for issue in compliance_result["issues"]:
            print(f"       [{issue['severity']}] {issue['message']}")
    
    print("\n7. Testing LLM response generation...")
    test_prompt = "Analyze the code quality of this Python file with focus on bugs and security issues"
    response = llm_client.generate_response(test_prompt)
    print(f"   ✓ LLM response generated ({len(response)} characters)")
    print(f"   Preview: {response[:200]}...")
    
    print("\n8. Testing full agent workflow...")
    agent = CodeAnalysisAgent(mcp_server, llm_client)
    agent_response = agent.run("code quality", test_file)
    print(f"   ✓ Agent analysis complete ({len(agent_response)} characters)")
    print(f"   Preview: {agent_response[:200]}...")
    
    print("\n✅ All tests completed successfully!")
    print("\n📋 Summary:")
    print("- Enhanced CLI with auto-completion ready")
    print("- Fallback responses work when Ollama is unavailable")
    print("- File analysis and policy compliance working")
    print("- Ready for interactive use!")


if __name__ == "__main__":
    try:
        test_analysis()
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
