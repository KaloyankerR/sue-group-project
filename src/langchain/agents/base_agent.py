"""
Base LangChain Agent for Code Analysis
"""

from typing import List, Dict, Any
from langchain_core.tools import Tool
from src.llm.ollama_client import OllamaLLMClient


class BaseAnalysisAgent:
    """Base class for all analysis agents"""
    
    def __init__(self, llm_client: OllamaLLMClient, tools: List[Tool], prompt_template: str):
        self.llm_client = llm_client
        self.tools = tools
        self.prompt_template = prompt_template
        self.memory = []
        
        # Create LangChain agent if available
        try:
            from langchain.agents import create_react_agent, AgentExecutor
            from langchain.memory import ConversationBufferWindowMemory
            
            self.memory = ConversationBufferWindowMemory(
                k=5,  # Keep last 5 conversations
                return_messages=True
            )
            
            # Create LangChain agent
            self.agent = create_react_agent(
                llm=llm_client.get_langchain_llm(),
                tools=tools,
                prompt=prompt_template
            )
            
            self.agent_executor = AgentExecutor(
                agent=self.agent,
                tools=tools,
                memory=self.memory,
                verbose=True,
                handle_parsing_errors=True
            )
            self.langchain_available = True
        except (ImportError, Exception) as e:
            # Fallback to basic agent without LangChain
            print(f"LangChain agent creation failed: {e}")
            self.langchain_available = False
            self.agent = None
            self.agent_executor = None
    
    def run(self, query: str, **kwargs) -> Dict[str, Any]:
        """Execute agent with query"""
        if self.langchain_available and self.agent_executor:
            try:
                return self.agent_executor.invoke({
                    "input": query,
                    **kwargs
                })
            except Exception as e:
                print(f"LangChain agent error: {e}")
                return self._fallback_run(query, **kwargs)
        else:
            return self._fallback_run(query, **kwargs)
    
    def _fallback_run(self, query: str, **kwargs) -> Dict[str, Any]:
        """Fallback execution without LangChain"""
        # Use the existing v3 agent logic
        from src.core.agent import CodeAnalysisAgent
        from src.mcp.server import CodeAnalysisMCPServer
        from src.core.team_policy import TeamPolicy
        
        # Create a basic MCP server for fallback
        team_policy = TeamPolicy()
        mcp_server = CodeAnalysisMCPServer(team_policy)
        
        # Create basic agent
        basic_agent = CodeAnalysisAgent(mcp_server, self.llm_client)
        
        # Execute with basic tools
        filepath = kwargs.get('filepath', 'sample.py')
        response = basic_agent.run(query, filepath)
        
        return {
            "output": response,
            "tools_used": ["basic_agent"],
            "langchain_used": False
        }
