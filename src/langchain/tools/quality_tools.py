"""
LangChain tools for code quality analysis
"""

from langchain_core.tools import Tool
from typing import List
from src.mcp.server import CodeAnalysisMCPServer


def create_quality_tools(mcp_server: CodeAnalysisMCPServer) -> List[Tool]:
    """Convert MCP server quality tools to LangChain tools"""
    
    def run_linter_wrapper(filepath: str) -> str:
        """Wrapper for run_linter tool"""
        result = mcp_server.run_linter(filepath)
        if result.get("success"):
            issues = result.get("issues", [])
            summary = result.get("summary", {})
            return f"Linter Results for {result.get('filepath')}:\nTotal Issues: {summary.get('total_issues', 0)}\nErrors: {summary.get('errors', 0)}\nWarnings: {summary.get('warnings', 0)}\nInfo: {summary.get('info', 0)}\n\nIssues:\n" + "\n".join([f"Line {issue.get('line', '?')}: [{issue.get('severity', 'unknown').upper()}] {issue.get('message', 'No message')}" for issue in issues])
        else:
            return f"Error running linter: {result.get('error', 'Unknown error')}"
    
    def check_policy_compliance_wrapper(filepath: str, content: str) -> str:
        """Wrapper for check_policy_compliance tool"""
        result = mcp_server.check_policy_compliance(filepath, content)
        if result.get("success"):
            issues = result.get("issues", [])
            compliant = result.get("compliant", False)
            return f"Policy Compliance for {filepath}:\nCompliant: {compliant}\nIssues: {len(issues)}\n" + "\n".join([f"- [{issue.get('severity', 'unknown').upper()}] {issue.get('message', 'No message')}" for issue in issues])
        else:
            return f"Error checking policy compliance: {result.get('error', 'Unknown error')}"
    
    return [
        Tool(
            name="run_linter",
            description="Run code quality checks and linting",
            func=run_linter_wrapper
        ),
        Tool(
            name="check_policy_compliance",
            description="Check if code meets team policy standards",
            func=check_policy_compliance_wrapper
        )
    ]
