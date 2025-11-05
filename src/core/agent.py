"""
Code Analysis Agent
"""

import json
from typing import Dict, List, Optional
from src.mcp.server import CodeAnalysisMCPServer
from src.llm.ollama_client import OllamaLLMClient
from src.core.cache_manager import AnalysisCacheManager


class CodeAnalysisAgent:
    """Agent that orchestrates analysis using MCP server and self-hosted LLM"""
    
    def __init__(self, mcp_server: CodeAnalysisMCPServer, llm_client: OllamaLLMClient, 
                 enable_cache: bool = True, cache_max_size: int = 100, cache_ttl: int = 3600):
        self.mcp_server = mcp_server
        self.llm_client = llm_client
        self.memory = []
        self.enable_cache = enable_cache
        self.cache_manager = AnalysisCacheManager(max_size=cache_max_size, ttl_seconds=cache_ttl) if enable_cache else None
    
    def plan_analysis(self, user_query: str, filepath: str = "sample.py") -> List[tuple]:
        """Decide what tools to call based on user query"""
        plan = []
        
        if "analyze" in user_query.lower():
            plan.append(("read_file", {"filepath": filepath}))
            plan.append(("analyze_code", {"content": ""}))
        
        if "compliance" in user_query.lower() or "policy" in user_query.lower():
            plan.append(("check_policy_compliance", {"filepath": filepath, "content": ""}))
        
        if "quality" in user_query.lower() or "lint" in user_query.lower():
            plan.append(("run_linter", {"filepath": filepath}))
        
        if not plan:
            plan.append(("get_codebase_summary", {}))
        
        return plan
    
    def execute_plan(self, plan: List[tuple], file_content: str = "", user_query: str = "") -> Dict:
        """Execute the planned tool calls with caching support"""
        results = {}
        
        for tool_name, params in plan:
            if tool_name not in self.mcp_server.tools:
                continue
            
            # Check cache first
            filepath = params.get("filepath", "")
            cached_result = None
            
            if self.enable_cache and self.cache_manager and filepath:
                analysis_type = self._get_analysis_type_from_tool(tool_name)
                cached_result = self.cache_manager.get(filepath, analysis_type, user_query)
                
                if cached_result:
                    print(f"  ✓ {tool_name} (cached)")
                    results[tool_name] = cached_result
                    continue
            
            # Execute tool if not cached
            tool = self.mcp_server.tools[tool_name]
            
            # Fill in file content if needed
            if "content" in params and params["content"] == "":
                params["content"] = file_content
            
            result = tool(**params)
            results[tool_name] = result
            print(f"  ✓ {tool_name}")
            
            # Store in cache
            if self.enable_cache and self.cache_manager and filepath and result.get("success"):
                analysis_type = self._get_analysis_type_from_tool(tool_name)
                self.cache_manager.set(filepath, analysis_type, result, user_query)
        
        return results
    
    def _get_analysis_type_from_tool(self, tool_name: str) -> str:
        """Map tool name to analysis type for caching"""
        tool_mapping = {
            "run_linter": "linter",
            "check_policy_compliance": "policy",
            "analyze_code": "analysis",
            "read_file": "file_read"
        }
        return tool_mapping.get(tool_name, "general")
    
    def synthesize_response(self, results: Dict, user_query: str, stream: bool = True) -> str:
        """Use LLM to synthesize results into detailed response with code blocks"""
        
        # Build detailed context for LLM
        context = f"User Query: {user_query}\n\n"
        context += "Analysis Results:\n"
        
        # Add file information if available
        if "read_file" in results and results["read_file"].get("success"):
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
        
        # Get LLM response with streaming
        response = self.llm_client.generate_response(context, stream=stream)
        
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
        
        # Execute tools with caching
        print("📋 Executing tools:")
        results = self.execute_plan(plan, file_content, user_query)
        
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
    
    def get_cache_stats(self) -> Optional[Dict]:
        """Get cache statistics"""
        if self.cache_manager:
            return self.cache_manager.get_stats()
        return None
    
    def invalidate_cache(self, filepath: Optional[str] = None, analysis_type: Optional[str] = None) -> int:
        """Invalidate cache entries"""
        if self.cache_manager:
            return self.cache_manager.invalidate(filepath, analysis_type)
        return 0
    
    def clear_cache(self) -> None:
        """Clear all cache entries"""
        if self.cache_manager:
            self.cache_manager.clear()
