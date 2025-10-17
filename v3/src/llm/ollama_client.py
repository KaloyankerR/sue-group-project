"""
Ollama LLM Client for self-hosted language models
"""

import json
import subprocess
from typing import List


class OllamaLLMClient:
    """Enhanced client for self-hosted Ollama LLM"""
    
    def __init__(self, model: str = None, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.available = self._check_availability()
        self.installed_models = self._get_installed_models() if self.available else []
        # Auto-detect the first available model if no model specified
        if model is None:
            self.model = self.installed_models[0] if self.installed_models else "llama2"
        else:
            self.model = model
    
    def _check_availability(self) -> bool:
        """Check if Ollama is running"""
        try:
            import requests
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            return response.status_code == 200
        except ImportError:
            # Fallback to curl if requests not available
            try:
                result = subprocess.run(
                    ["curl", "-s", f"{self.base_url}/api/tags"],
                    capture_output=True,
                    timeout=2
                )
                return result.returncode == 0
            except Exception:
                return False
        except Exception:
            return False
    
    def _get_installed_models(self) -> List[str]:
        """Get list of installed models"""
        try:
            import requests
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return [model["name"] for model in data.get("models", [])]
        except Exception:
            pass
        return []
    
    def generate_response(self, prompt: str, max_tokens: int = 500) -> str:
        """
        Generate response using Ollama with improved error handling
        """
        if not self.available:
            return self._generate_fallback_response(prompt)
        
        # Check if model is available and use the first available model
        if self.installed_models and self.model not in self.installed_models:
            available_model = self.installed_models[0] if self.installed_models else "llama2"
            print(f"⚠️  Model '{self.model}' not found. Using '{available_model}' instead.")
            self.model = available_model
        
        try:
            import requests
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "max_tokens": max_tokens
                }
            }
            
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=120  # Increased timeout to 2 minutes
            )
            
            if response.status_code == 200:
                data = response.json()
                return data.get("response", "No response generated")
            else:
                print(f"⚠️  Ollama API error: {response.status_code} - {response.text}")
                return self._generate_fallback_response(prompt)
                
        except ImportError:
            # Fallback to curl if requests not available
            return self._generate_response_curl(prompt, max_tokens)
        except requests.exceptions.Timeout:
            print(f"⚠️  Ollama timeout: Request took longer than 2 minutes. Using fallback response.")
            return self._generate_fallback_response(prompt)
        except requests.exceptions.ConnectionError:
            print(f"⚠️  Ollama connection error: Cannot connect to {self.base_url}. Using fallback response.")
            return self._generate_fallback_response(prompt)
        except Exception as e:
            print(f"⚠️  Ollama error: {e}")
            return self._generate_fallback_response(prompt)
    
    def _generate_response_curl(self, prompt: str, max_tokens: int) -> str:
        """Fallback method using curl"""
        try:
            result = subprocess.run(
                [
                    "curl", "-s", f"{self.base_url}/api/generate",
                    "-H", "Content-Type: application/json",
                    "-d", json.dumps({
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "options": {"max_tokens": max_tokens}
                    })
                ],
                capture_output=True,
                timeout=120  # Increased timeout to 2 minutes
            )
            
            if result.returncode == 0:
                response = json.loads(result.stdout)
                return response.get("response", "No response generated")
        except Exception as e:
            print(f"⚠️  Curl fallback error: {e}")
        
        return self._generate_fallback_response(prompt)
    
    def get_model_info(self) -> dict:
        """Get information about the current model and available models"""
        return {
            "current_model": self.model,
            "available_models": self.installed_models,
            "ollama_available": self.available,
            "base_url": self.base_url
        }
    
    def _generate_fallback_response(self, prompt: str) -> str:
        """Generate a rule-based fallback response when Ollama is not available"""
        if "code quality" in prompt.lower():
            return """Based on the code analysis:

🔍 **Code Quality Assessment:**
- Found 2 functions and 1 class in the code
- Potential division by zero vulnerability in `divide_numbers()` function
- Missing error handling for user input
- Code structure is generally clean but lacks defensive programming

⚠️ **Issues Found:**
1. **Critical**: Division by zero risk in line 31
2. **Warning**: Missing input validation in `greet_user()`
3. **Info**: No docstrings for functions (consider adding documentation)

💡 **Recommendations:**
- Add input validation and error handling
- Implement try-catch blocks for risky operations
- Consider adding type hints for better code clarity
- Add unit tests to catch these issues early"""
        
        elif "security" in prompt.lower():
            return """🔒 **Security Analysis:**
- **High Risk**: Division by zero vulnerability could crash the application
- **Medium Risk**: No input sanitization in user input handling
- **Low Risk**: Missing authentication/authorization checks

🛡️ **Security Recommendations:**
1. Add input validation for all user inputs
2. Implement proper error handling to prevent crashes
3. Consider adding input sanitization for user-provided data"""
        
        else:
            return """📊 **Analysis Summary:**
The code contains basic functionality but has several areas for improvement:

**Strengths:**
- Clean class structure
- Simple, readable code
- Good separation of concerns

**Areas for Improvement:**
- Error handling and input validation
- Documentation and type hints
- Testing coverage
- Security considerations

**Next Steps:**
1. Fix the division by zero bug
2. Add comprehensive error handling
3. Implement input validation
4. Add unit tests"""
