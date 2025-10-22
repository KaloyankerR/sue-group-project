"""
Multi-Agent Coordinator
"""

from .base_agent import BaseAnalysisAgent
from .security_agent import SecurityAnalysisAgent
from .quality_agent import QualityAnalysisAgent
from typing import Dict, List, Any
from langchain_core.tools import Tool


class MultiAgentCoordinator(BaseAnalysisAgent):
    """Coordinates multiple specialized agents"""
    
    def __init__(self, llm_client, tools: List[Tool]):
        self.security_agent = SecurityAnalysisAgent(llm_client, tools)
        self.quality_agent = QualityAnalysisAgent(llm_client, tools)
        
        prompt_template = """
        You are a coordinator that synthesizes results from multiple analysis agents.
        Combine insights from security, quality, and performance analysis.
        Provide a comprehensive analysis with prioritized recommendations.
        """
        
        super().__init__(llm_client, tools, prompt_template)
    
    def comprehensive_analysis(self, filepath: str) -> Dict[str, Any]:
        """Run comprehensive analysis using all agents"""
        results = {}
        
        # Run security analysis
        try:
            security_result = self.security_agent.analyze_file(filepath, "security")
            results["security"] = security_result
        except Exception as e:
            results["security"] = {"error": str(e)}
        
        # Run quality analysis
        try:
            quality_result = self.quality_agent.analyze_file(filepath, "quality")
            results["quality"] = quality_result
        except Exception as e:
            results["quality"] = {"error": str(e)}
        
        # Synthesize results
        synthesis_query = f"""
        Synthesize the following analysis results for file {filepath}:
        
        Security Analysis: {results.get('security', {})}
        Quality Analysis: {results.get('quality', {})}
        
        Provide a comprehensive summary with prioritized recommendations.
        """
        
        try:
            synthesis_result = self.run(synthesis_query)
            results["synthesis"] = synthesis_result
        except Exception as e:
            results["synthesis"] = {"error": str(e)}
        
        return results



