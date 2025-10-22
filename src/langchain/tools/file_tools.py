"""
LangChain tools for file operations
"""

from langchain_core.tools import Tool
from typing import List
from src.mcp.server import CodeAnalysisMCPServer


def create_file_tools(mcp_server: CodeAnalysisMCPServer) -> List[Tool]:
    """Convert MCP server tools to LangChain tools"""
    
    def read_file_wrapper(filepath: str) -> str:
        """Wrapper for read_file tool"""
        result = mcp_server.read_file(filepath)
        if result.get("success"):
            return f"File: {result.get('filepath')}\nLines: {result.get('lines')}\nContent:\n{result.get('content', '')}"
        else:
            return f"Error reading file: {result.get('error', 'Unknown error')}"
    
    def analyze_code_wrapper(content: str) -> str:
        """Wrapper for analyze_code tool"""
        result = mcp_server.analyze_code(content)
        if result.get("success"):
            analysis = result.get("analysis", {})
            return f"Code Analysis:\nFunctions: {analysis.get('functions', 0)}\nClasses: {analysis.get('classes', 0)}\nImports: {analysis.get('imports', 0)}\nComments: {analysis.get('comments', 0)}\nTotal Lines: {analysis.get('total_lines', 0)}\nAvg Line Length: {analysis.get('avg_line_length', 0):.1f}"
        else:
            return f"Error analyzing code: {result.get('error', 'Unknown error')}"
    
    return [
        Tool(
            name="read_file",
            description="Read and analyze a code file",
            func=read_file_wrapper
        ),
        Tool(
            name="analyze_code",
            description="Analyze code structure and metrics",
            func=analyze_code_wrapper
        )
    ]
