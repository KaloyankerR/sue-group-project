#!/usr/bin/env python3
"""
Test script to verify Ollama client fixes
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from src.llm.ollama_client import OllamaLLMClient

def test_ollama_fixes():
    """Test the Ollama client fixes"""
    print("🧪 Testing Ollama Client Fixes")
    print("=" * 40)
    
    # Test 1: Auto-detect model
    print("1. Testing auto-detection of available models...")
    client = OllamaLLMClient()  # No model specified
    
    model_info = client.get_model_info()
    print(f"   Current model: {model_info['current_model']}")
    print(f"   Available models: {model_info['available_models']}")
    print(f"   Ollama available: {model_info['ollama_available']}")
    print()
    
    # Test 2: Model fallback
    print("2. Testing model fallback...")
    client_with_wrong_model = OllamaLLMClient(model="nonexistent-model")
    print(f"   Requested model: nonexistent-model")
    print(f"   Actual model: {client_with_wrong_model.model}")
    print()
    
    # Test 3: Timeout handling
    print("3. Testing timeout handling...")
    test_prompt = "Analyze this code for quality issues: def test(): pass"
    print(f"   Prompt: {test_prompt}")
    print("   Generating response...")
    
    try:
        response = client.generate_response(test_prompt, max_tokens=100)
        print(f"   Response length: {len(response)} characters")
        print(f"   Response preview: {response[:100]}...")
    except Exception as e:
        print(f"   Error: {e}")
    
    print()
    print("✅ Ollama client fixes test completed!")

if __name__ == "__main__":
    test_ollama_fixes()
