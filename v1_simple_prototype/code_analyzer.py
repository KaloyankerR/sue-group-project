"""
Simple Code Analyzer using Ollama
"""

import json
import requests
import sys
from pathlib import Path


class SimpleCodeAnalyzer:
    def __init__(self, ollama_url="http://localhost:11434"):
        self.ollama_url = ollama_url
        self.api_url = f"{ollama_url}/api/generate"

    def check_ollama(self):
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False

    def analyze_code(self, code, filename):
        """Analyze code with Ollama"""
        prompt = f"""
Analyze this code and tell me if it's stable and well-written.

File: {filename}
Code: {code}

Please respond with JSON in this format:
{{
    "is_stable": true or false,
    "score": number from 1-10,
    "issues": ["list of problems"],
    "suggestions": ["list of improvements"],
    "summary": "brief summary"
}}
"""

        try:
            payload = {"model": "llama2", "prompt": prompt, "stream": False}
            # stream is how the response is returned (all at once or at chunks)

            print("Analyzing code...")
            response = requests.post(self.api_url, json=payload, timeout=60)
            response.raise_for_status()

            result = response.json()
            return result.get("response", "")

        except Exception as e:
            print(f"Error: {e}")
            return None

    def parse_result(self, response):
        """Parse the AI response"""
        try:
            # Find JSON in response
            start = response.find("{")
            end = response.rfind("}") + 1

            if start == -1 or end == 0:
                return None

            json_str = response[start:end]
            return json.loads(json_str)

        except:
            return None

    def print_results(self, result, filename):
        """Print analysis results"""
        print("=" * 60)
        print(f"ANALYSIS RESULTS: {filename}")
        print("=" * 60)

        status = "✅ STABLE" if result.get("is_stable") else "⚠️  NEEDS WORK"
        print(f"Status: {status}")
        print(f"Score: {result.get('score', 0)}/10")

        print(f"\nSummary:")
        print(f"{result.get('summary', 'No summary available')}")

        issues = result.get("issues", [])
        if issues:
            print(f"\nIssues found ({len(issues)}):")
            for i, issue in enumerate(issues, 1):
                print(f"  {i}. {issue}")

        suggestions = result.get("suggestions", [])
        if suggestions:
            print(f"\nSuggestions ({len(suggestions)}):")
            for i, suggestion in enumerate(suggestions, 1):
                print(f"  {i}. {suggestion}")

        print("=" * 60)


def main():
    if len(sys.argv) != 2:
        print("Usage: python code_analyzer.py <filename>")
        print("Example: python code_analyzer.py test_code.py")
        sys.exit(1)

    filename = sys.argv[1]

    # Check if file exists
    if not Path(filename).exists():
        print(f"Error: File '{filename}' not found")
        sys.exit(1)

    # Create analyzer
    analyzer = SimpleCodeAnalyzer()

    # Check if Ollama is running
    if not analyzer.check_ollama():
        print("Error: Ollama is not running!")
        print("Please start Ollama with: ollama serve")
        print("And install llama2 with: ollama pull llama2")
        sys.exit(1)

    # Read file
    try:
        with open(filename, "r") as f:
            code = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    # Analyze code
    response = analyzer.analyze_code(code, filename)
    if not response:
        print("Failed to analyze code")
        sys.exit(1)

    # Parse and display results
    result = analyzer.parse_result(response)
    if result:
        analyzer.print_results(result, filename)
    else:
        print("Could not parse analysis results")
        print("Raw response:", response)


if __name__ == "__main__":
    main()
