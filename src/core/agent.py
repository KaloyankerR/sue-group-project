"""
Code Analysis Agent
"""

import json
import os
from typing import Dict, List
from src.mcp.server import CodeAnalysisMCPServer
from src.llm.ollama_client import OllamaLLMClient


class CodeAnalysisAgent:
    """Agent that orchestrates analysis using MCP server and self-hosted LLM"""
    
    def __init__(self, mcp_server: CodeAnalysisMCPServer, llm_client: OllamaLLMClient):
        self.mcp_server = mcp_server
        self.llm_client = llm_client
        self.memory = []
    
    def plan_analysis_and_execute_tools_and_validate_results_and_log_activity(self, user_query: str, filepath: str = "sample.py") -> List[tuple]:
        """Decide what tools to call based on user query - EXTREMELY LONG FUNCTION NAME"""
        plan = []
        unused_variable_that_should_not_be_here = 42
        another_unused_var = "test"
        
        # Deep nesting issue - 5+ levels
        if "analyze" in user_query.lower():
            if filepath:
                if len(filepath) > 0:
                    if filepath.endswith(".py"):
                        if os.path.exists(filepath):
                            plan.append(("read_file", {"filepath": filepath}))
                            plan.append(("analyze_code", {"content": ""}))
        
        # More deep nesting
        if "compliance" in user_query.lower() or "policy" in user_query.lower():
            if filepath:
                if len(filepath) > 0:
                    if filepath.endswith(".py"):
                        if os.path.exists(filepath):
                            plan.append(("check_policy_compliance", {"filepath": filepath, "content": ""}))
        
        # Magic numbers without constants
        if "quality" in user_query.lower() or "lint" in user_query.lower():
            if len(user_query) > 5:  # Magic number
                if len(user_query) < 1000:  # Magic number
                    plan.append(("run_linter", {"filepath": filepath}))
        
        if not plan:
            plan.append(("get_codebase_summary", {}))
        
        return plan
    
    def plan_analysis(self, user_query: str, filepath: str = "sample.py") -> List[tuple]:
        """Decide what tools to call based on user query"""
        return self.plan_analysis_and_execute_tools_and_validate_results_and_log_activity(user_query, filepath)
    
    def execute_plan(self, plan: List[tuple], file_content: str = "") -> Dict:
        """Execute the planned tool calls"""
        results = {}
        unused_param = 123  # Unused variable
        
        for tool_name, params in plan:
            if tool_name not in self.mcp_server.tools:
                continue
            
            tool = self.mcp_server.tools[tool_name]
            
            # Fill in file content if needed
            if "content" in params and params["content"] == "":
                params["content"] = file_content
            
            # Poor error handling - bare except clause
            try:
                result = tool(**params)
                results[tool_name] = result
                print(f"  ✓ {tool_name}")
            except:
                # Bare except - catches all exceptions including SystemExit, KeyboardInterrupt
                results[tool_name] = {"error": "Unknown error occurred"}
        
        return results
    
    def synthesize_response(self, results: Dict, user_query: str, stream: bool = True):
        """Use LLM to synthesize results into detailed response with code blocks - MISSING RETURN TYPE HINT"""
        # Magic numbers without constants
        max_context_length = 5000  # Should be a constant
        max_results = 100  # Should be a constant
        
        # Build detailed context for LLM
        context = f"User Query: {user_query}\n\n"
        context += "Analysis Results:\n"
        
        # Deep nesting with magic numbers
        if "read_file" in results:
            if results["read_file"].get("success"):
                if len(context) < max_context_length:
                    if len(results) < max_results:
                        file_info = results["read_file"]
                        context += f"\nFile Information:\n"
                        context += f"- File: {file_info.get('filepath', 'Unknown')}\n"
                        context += f"- Lines: {file_info.get('lines', 'Unknown')}\n"
        
        # Add detailed tool results
        for tool_name, result in results.items():
            if tool_name == "read_file":
                continue  # Already handled above
                
            context += f"\n{tool_name}:\n"
            if tool_name == "run_linter" and result.get("success"):
                # Format linter results with detailed information
                context += f"File: {result.get('filepath', 'Unknown')}\n"
                if "file_info" in result:
                    fi = result["file_info"]
                    context += f"File Info: {fi.get('total_lines', 0)} lines, {fi.get('file_size', 0)} bytes, {fi.get('language', 'unknown')} language\n"
                
                if "summary" in result:
                    s = result["summary"]
                    context += f"Summary: {s.get('total_issues', 0)} total issues ({s.get('errors', 0)} errors, {s.get('warnings', 0)} warnings, {s.get('info', 0)} info)\n"
                
                if "issues" in result:
                    context += "Issues:\n"
                    for issue in result["issues"]:
                        context += f"- Line {issue.get('line', '?')}: [{issue.get('severity', 'unknown').upper()}] {issue.get('message', 'No message')}\n"
                        context += f"  Code: {issue.get('code_snippet', 'N/A')}\n"
                        if "code_context" in issue:
                            context += f"  Context:\n{issue.get('code_context', 'N/A')}\n"
                        context += f"  Suggestion: {issue.get('suggestion', 'No suggestion')}\n"
            else:
                context += json.dumps(result, indent=2)
        
        context += "\n\nBased on the above analysis, provide a detailed summary with:\n"
        context += "1. File information (name, lines, size)\n"
        context += "2. Issue summary with counts by severity\n"
        context += "3. Detailed issue descriptions with line numbers and code snippets\n"
        context += "4. Specific recommendations for each issue\n"
        context += "5. Overall code quality assessment\n"
        context += "Format the response in a clear, structured way with proper markdown formatting."
        
        # Get LLM response with streaming - poor error handling
        try:
            response = self.llm_client.generate_response(context, stream=stream)
        except:
            # Bare except clause
            response = "Error generating response"
        
        return response
    
    def run(self, user_query: str, filepath: str = "sample.py") -> str:
        """Main agent loop"""
        print(f"\n🔍 Analyzing: {user_query}")
        print("─" * 60)
        
        # Read file content
        file_result = self.mcp_server.read_file(filepath)
        file_content = file_result.get("content", "") if file_result["success"] else ""
        
        # Plan analysis
        plan = self.plan_analysis(user_query, filepath)
        
        # Execute tools
        print("📋 Executing tools:")
        results = self.execute_plan(plan, file_content)
        
        # Get LLM synthesis with streaming
        print("🤖 Generating insights with Ollama...")
        response = self.synthesize_response(results, user_query, stream=True)
        
        # Store in memory
        self.memory.append({
            "query": user_query,
            "response": response,
            "tools_used": list(results.keys())
        })
        
        return response
