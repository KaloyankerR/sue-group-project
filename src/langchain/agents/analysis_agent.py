"""
Main Code Analysis Agent with LangChain
"""

from .base_agent import BaseAnalysisAgent
from langchain_core.tools import Tool
from typing import List


class CodeAnalysisAgent(BaseAnalysisAgent):
    """Main code analysis agent with LangChain"""
    
    def __init__(self, llm_client, tools: List[Tool]):
        prompt_template = """
        You are a code analysis expert. Analyze the provided code for:
        1. Code quality issues
        2. Security vulnerabilities  
        3. Performance problems
        4. Best practices violations
        5. Policy compliance
        
        Use the available tools to gather information and provide detailed analysis.
        Always provide specific line numbers and actionable recommendations.
        """
        
        super().__init__(llm_client, tools, prompt_template)
    
    def analyze_file(self, filepath: str, analysis_type: str = "comprehensive") -> dict:
        """Analyze a code file with specified analysis type"""
        query = f"Analyze file {filepath} for {analysis_type} analysis"
        return self.run(query, filepath=filepath)
