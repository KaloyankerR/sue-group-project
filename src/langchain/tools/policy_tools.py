"""
LangChain tools for policy compliance
"""

from langchain_core.tools import Tool
from typing import List
from src.mcp.server import CodeAnalysisMCPServer


def create_policy_tools(mcp_server: CodeAnalysisMCPServer) -> List[Tool]:
    """Convert MCP server policy tools to LangChain tools"""
    
    def get_codebase_summary_wrapper() -> str:
        """Wrapper for get_codebase_summary tool"""
        result = mcp_server.get_codebase_summary()
        return f"Codebase Summary:\nTotal Files: {result.get('total_files', 0)}\nTotal Lines: {result.get('total_lines', 0)}\nLanguages: {', '.join(result.get('languages', []))}\nTeam Policy Active: {result.get('team_policy_active', False)}"
    
    return [
        Tool(
            name="get_codebase_summary",
            description="Get codebase metadata and summary",
            func=get_codebase_summary_wrapper
        )
    ]
