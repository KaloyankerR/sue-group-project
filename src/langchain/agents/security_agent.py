"""
Security Analysis Agent
"""

from .base_agent import BaseAnalysisAgent
from langchain_core.tools import Tool
from typing import List


class SecurityAnalysisAgent(BaseAnalysisAgent):
    """Specialized agent for security analysis"""
    
    def __init__(self, llm_client, tools: List[Tool]):
        prompt_template = """
        You are a security expert. Focus on:
        1. SQL injection vulnerabilities
        2. XSS vulnerabilities
        3. Hardcoded secrets
        4. Input validation issues
        5. Authentication/authorization problems
        
        Provide specific security recommendations with severity levels.
        """
        
        super().__init__(llm_client, tools, prompt_template)
