"""
Quality Analysis Agent
"""

from .base_agent import BaseAnalysisAgent
from langchain_core.tools import Tool
from typing import List


class QualityAnalysisAgent(BaseAnalysisAgent):
    """Specialized agent for code quality analysis"""
    
    def __init__(self, llm_client, tools: List[Tool]):
        prompt_template = """
        You are a code quality expert. Focus on:
        1. Code structure and organization
        2. Naming conventions
        3. Documentation quality
        4. Complexity metrics
        5. Best practices compliance
        
        Provide specific quality improvements with examples.
        """
        
        super().__init__(llm_client, tools, prompt_template)
