#!/usr/bin/env python3
"""
Test script for LangChain integration
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))

def test_langchain_availability():
    """Test if LangChain dependencies are available"""
    print("🧪 Testing LangChain availability...")
    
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
        print("✅ LangChain tools available")
    except ImportError as e:
        print(f"❌ LangChain tools not available: {e}")
        return False
    
    return True

def test_ollama_client():
    """Test Ollama client LangChain integration"""
    print("\n🧪 Testing Ollama client LangChain integration...")
    
    try:
        from llm.ollama_client import OllamaLLMClient
        
        client = OllamaLLMClient()
        print(f"✅ Ollama client created (available: {client.available})")
        
        # Test LangChain LLM creation
        langchain_llm = client.get_langchain_llm()
        print("✅ LangChain LLM wrapper created")
        
        # Test basic functionality
        if hasattr(langchain_llm, 'invoke'):
            print("✅ LangChain LLM has invoke method")
        else:
            print("⚠️  LangChain LLM missing invoke method")
        
        return True
    except Exception as e:
        print(f"❌ Ollama client test failed: {e}")
        return False

def test_langchain_tools():
    """Test LangChain tools creation"""
    print("\n🧪 Testing LangChain tools...")
    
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
        print(f"❌ LangChain tools test failed: {e}")
        return False

def test_agents():
    """Test LangChain agents"""
    print("\n🧪 Testing LangChain agents...")
    
    try:
        from llm.ollama_client import OllamaLLMClient
        from mcp.server import CodeAnalysisMCPServer
        from core.team_policy import TeamPolicy
        from langchain.tools import create_file_tools, create_quality_tools, create_policy_tools
        from langchain.agents import BaseAnalysisAgent, CodeAnalysisAgent, MultiAgentCoordinator
        from langchain_core.tools import Tool
        
        # Setup
        team_policy = TeamPolicy()
        mcp_server = CodeAnalysisMCPServer(team_policy)
        llm_client = OllamaLLMClient()
        
        # Create tools
        file_tools = create_file_tools(mcp_server)
        quality_tools = create_quality_tools(mcp_server)
        policy_tools = create_policy_tools(mcp_server)
        all_tools = file_tools + quality_tools + policy_tools
        
        # Test base agent
        base_agent = BaseAnalysisAgent(llm_client, all_tools, "Test prompt")
        print("✅ Base agent created")
        
        # Test analysis agent
        analysis_agent = CodeAnalysisAgent(llm_client, all_tools)
        print("✅ Analysis agent created")
        
        # Test coordinator
        coordinator = MultiAgentCoordinator(llm_client, all_tools)
        print("✅ Multi-agent coordinator created")
        
        return True
    except Exception as e:
        print(f"❌ LangChain agents test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 LangChain Integration Test Suite")
    print("=" * 50)
    
    tests = [
        test_langchain_availability,
        test_ollama_client,
        test_langchain_tools,
        test_agents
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
