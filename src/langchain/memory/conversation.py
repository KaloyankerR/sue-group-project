"""
Conversation Memory for LangChain Agents
"""

from typing import List, Dict, Any
import json


class ConversationMemory:
    """Simple conversation memory for analysis agents"""
    
    def __init__(self, max_history: int = 10):
        self.max_history = max_history
        self.history = []
    
    def add_interaction(self, query: str, response: str, tools_used: List[str] = None):
        """Add an interaction to memory"""
        interaction = {
            "query": query,
            "response": response,
            "tools_used": tools_used or [],
            "timestamp": self._get_timestamp()
        }
        
        self.history.append(interaction)
        
        # Keep only the last max_history interactions
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
    
    def get_recent_context(self, n: int = 3) -> str:
        """Get recent context for the LLM"""
        if not self.history:
            return ""
        
        recent = self.history[-n:]
        context = "Recent Analysis History:\n"
        
        for i, interaction in enumerate(recent):
            context += f"\n{i+1}. Query: {interaction['query']}\n"
            context += f"   Tools Used: {', '.join(interaction['tools_used'])}\n"
            context += f"   Response: {interaction['response'][:200]}...\n"
        
        return context
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def save_to_file(self, filepath: str):
        """Save memory to file"""
        try:
            with open(filepath, 'w') as f:
                json.dump(self.history, f, indent=2)
        except Exception as e:
            print(f"Error saving memory: {e}")
    
    def load_from_file(self, filepath: str):
        """Load memory from file"""
        try:
            with open(filepath, 'r') as f:
                self.history = json.load(f)
        except Exception as e:
            print(f"Error loading memory: {e}")
            self.history = []



