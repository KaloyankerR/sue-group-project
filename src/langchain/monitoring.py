"""
Monitoring and Callback Handler for LangChain Analysis
"""

from typing import Dict, Any
import logging
import time
from datetime import datetime


class AnalysisCallbackHandler:
    """Custom callback handler for monitoring LangChain analysis"""
    
    def __init__(self):
        self.actions = []
        self.tools_used = []
        self.start_time = None
        self.end_time = None
    
    def on_agent_action(self, action, **kwargs):
        """Log agent actions"""
        self.actions.append({
            "action": action,
            "timestamp": datetime.now().isoformat(),
            "kwargs": kwargs
        })
        logging.info(f"Agent action: {action}")
    
    def on_agent_finish(self, finish, **kwargs):
        """Log agent completion"""
        self.end_time = time.time()
        duration = self.end_time - self.start_time if self.start_time else 0
        
        logging.info(f"Agent finished: {finish} (duration: {duration:.2f}s)")
    
    def on_tool_start(self, serialized, input_str, **kwargs):
        """Log tool usage start"""
        tool_name = serialized.get('name', 'unknown')
        self.tools_used.append({
            "tool": tool_name,
            "start_time": time.time(),
            "input": input_str[:100] + "..." if len(input_str) > 100 else input_str
        })
        logging.info(f"Tool started: {tool_name}")
    
    def on_tool_end(self, output, **kwargs):
        """Log tool completion"""
        if self.tools_used:
            last_tool = self.tools_used[-1]
            last_tool["end_time"] = time.time()
            last_tool["duration"] = last_tool["end_time"] - last_tool["start_time"]
            last_tool["output_length"] = len(str(output))
        
        logging.info(f"Tool completed with output length: {len(str(output))}")
    
    def on_chain_start(self, serialized, inputs, **kwargs):
        """Log chain start"""
        self.start_time = time.time()
        logging.info("Analysis chain started")
    
    def get_summary(self) -> Dict[str, Any]:
        """Get analysis summary"""
        duration = self.end_time - self.start_time if self.start_time and self.end_time else 0
        
        return {
            "duration": duration,
            "actions_count": len(self.actions),
            "tools_used": [tool["tool"] for tool in self.tools_used],
            "tools_count": len(self.tools_used),
            "start_time": self.start_time,
            "end_time": self.end_time
        }


class AnalysisMonitor:
    """Monitor for LangChain analysis performance"""
    
    def __init__(self):
        self.sessions = []
        self.current_session = None
    
    def start_session(self, filepath: str, query: str):
        """Start a new analysis session"""
        self.current_session = {
            "filepath": filepath,
            "query": query,
            "start_time": time.time(),
            "callback_handler": AnalysisCallbackHandler()
        }
        return self.current_session["callback_handler"]
    
    def end_session(self, result: str):
        """End current analysis session"""
        if self.current_session:
            self.current_session["end_time"] = time.time()
            self.current_session["result"] = result
            self.current_session["duration"] = (
                self.current_session["end_time"] - self.current_session["start_time"]
            )
            
            # Get summary from callback handler
            summary = self.current_session["callback_handler"].get_summary()
            self.current_session["summary"] = summary
            
            self.sessions.append(self.current_session)
            self.current_session = None
    
    def get_performance_stats(self) -> Dict[str, Any]:
        """Get performance statistics"""
        if not self.sessions:
            return {"message": "No sessions recorded"}
        
        durations = [session["duration"] for session in self.sessions]
        tool_counts = [session["summary"]["tools_count"] for session in self.sessions]
        
        return {
            "total_sessions": len(self.sessions),
            "average_duration": sum(durations) / len(durations),
            "min_duration": min(durations),
            "max_duration": max(durations),
            "average_tools_per_session": sum(tool_counts) / len(tool_counts),
            "most_used_tools": self._get_most_used_tools()
        }
    
    def _get_most_used_tools(self) -> Dict[str, int]:
        """Get most frequently used tools"""
        tool_usage = {}
        for session in self.sessions:
            for tool in session["summary"]["tools_used"]:
                tool_usage[tool] = tool_usage.get(tool, 0) + 1
        
        return dict(sorted(tool_usage.items(), key=lambda x: x[1], reverse=True))
    
    def get_recent_sessions(self, n: int = 5) -> list:
        """Get recent analysis sessions"""
        return self.sessions[-n:] if self.sessions else []



