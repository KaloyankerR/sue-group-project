#!/usr/bin/env python3
"""
Simple test for LangChain integration
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))

def test_basic_imports():
    """Test basic imports"""
    print("🧪 Testing basic imports...")
    
    try:
        import langchain
        print(f"✅ LangChain {langchain.__version__} available")
    except ImportError as e:
        print(f"❌ LangChain not available: {e}")
        return False
    
    try:
        from langchain_ollama import OllamaLLM
        print("✅ langchain-ollama available")
    except ImportError as e:
        print(f"❌ langchain-ollama not available: {e}")
        return False
    
    try:
        from langchain_core.tools import Tool
        print("✅ LangChain core tools available")
    except ImportError as e:
        print(f"❌ LangChain core tools not available: {e}")
        return False
    
    return True

def test_ollama_integration():
    """Test Ollama integration"""
    print("\n🧪 Testing Ollama integration...")
    
    try:
        from llm.ollama_client import OllamaLLMClient
        
        client = OllamaLLMClient()
        print(f"✅ Ollama client created (available: {client.available})")
        
        # Test LangChain LLM creation
        langchain_llm = client.get_langchain_llm()
        print("✅ LangChain LLM wrapper created")
        
        return True
    except Exception as e:
        print(f"❌ Ollama integration test failed: {e}")
        return False

def test_tools_creation():
    """Test tool creation"""
    print("\n🧪 Testing tool creation...")
    
    try:
        from mcp.server import CodeAnalysisMCPServer
        from core.team_policy import TeamPolicy
        from langchain.tools import create_file_tools, create_quality_tools, create_policy_tools
        
        # Create MCP server
        team_policy = TeamPolicy()
        mcp_server = CodeAnalysisMCPServer(team_policy)
        
        # Create tools
        file_tools = create_file_tools(mcp_server)
        quality_tools = create_quality_tools(mcp_server)
        policy_tools = create_policy_tools(mcp_server)
        
        print(f"✅ Created {len(file_tools)} file tools")
        print(f"✅ Created {len(quality_tools)} quality tools")
        print(f"✅ Created {len(policy_tools)} policy tools")
        
        return True
    except Exception as e:
        print(f"❌ Tool creation test failed: {e}")
        return False

def test_basic_agent():
    """Test basic agent creation"""
    print("\n🧪 Testing basic agent creation...")
    
    try:
        from llm.ollama_client import OllamaLLMClient
        from mcp.server import CodeAnalysisMCPServer
        from core.team_policy import TeamPolicy
        from langchain.tools import create_file_tools
        from langchain.agents import BaseAnalysisAgent
        
        # Setup
        team_policy = TeamPolicy()
        mcp_server = CodeAnalysisMCPServer(team_policy)
        llm_client = OllamaLLMClient()
        
        # Create tools
        file_tools = create_file_tools(mcp_server)
        
        # Test base agent
        base_agent = BaseAnalysisAgent(llm_client, file_tools, "Test prompt")
        print("✅ Base agent created")
        
        return True
    except Exception as e:
        print(f"❌ Basic agent test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Simple LangChain Integration Test")
    print("=" * 40)
    
    tests = [
        test_basic_imports,
        test_ollama_integration,
        test_tools_creation,
        test_basic_agent
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! LangChain integration is working.")
        return True
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)



