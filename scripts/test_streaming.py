#!/usr/bin/env python3
"""
Test script to demonstrate streaming responses
"""

import sys
import os
import time

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'src'))

from src.llm.ollama_client import OllamaLLMClient

def test_streaming():
    """Test streaming vs non-streaming responses"""
    print("🧪 Testing Streaming Responses")
    print("=" * 40)
    
    # Initialize client
    client = OllamaLLMClient()
    
    test_prompt = """Analyze this Python code for quality issues:

def calculate_total(items):
    total = 0
    for item in items:
        total += item['price'] * item['quantity']
    return total

def process_user_data(user_data):
    if user_data:
        return user_data.strip().lower()
    return None

Please provide a detailed analysis with specific recommendations."""
    
    print("📝 Test Prompt:")
    print(test_prompt)
    print()
    
    # Test 1: Streaming response
    print("🔄 Test 1: Streaming Response")
    print("-" * 30)
    print("🤖 Generating streaming response...")
    start_time = time.time()
    
    streaming_response = client.generate_response(test_prompt, max_tokens=300, stream=True)
    
    end_time = time.time()
    print(f"\n⏱️  Streaming completed in {end_time - start_time:.2f} seconds")
    print(f"📊 Response length: {len(streaming_response)} characters")
    print()
    
    # Test 2: Non-streaming response
    print("📦 Test 2: Non-Streaming Response")
    print("-" * 30)
    print("🤖 Generating non-streaming response...")
    start_time = time.time()
    
    non_streaming_response = client.generate_response(test_prompt, max_tokens=300, stream=False)
    
    end_time = time.time()
    print(f"\n⏱️  Non-streaming completed in {end_time - start_time:.2f} seconds")
    print(f"📊 Response length: {len(non_streaming_response)} characters")
    print()
    
    # Test 3: Toggle streaming
    print("🔄 Test 3: Toggle Streaming")
    print("-" * 30)
    print(f"Current streaming status: {client.enable_streaming}")
    
    client.toggle_streaming()
    print(f"After toggle: {client.enable_streaming}")
    
    client.toggle_streaming(False)
    print(f"Set to False: {client.enable_streaming}")
    
    client.toggle_streaming(True)
    print(f"Set to True: {client.enable_streaming}")
    
    print()
    print("✅ Streaming tests completed!")

if __name__ == "__main__":
    test_streaming()



