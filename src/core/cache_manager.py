"""
Analysis Result Cache Manager
Provides LRU caching for code analysis results to improve performance
"""

import hashlib
import json
import os
import time
from collections import OrderedDict
from typing import Any, Dict, Optional, Tuple


class AnalysisCacheManager:
    """LRU cache manager for analysis results with file modification tracking"""
    
    def __init__(self, max_size: int = 100, ttl_seconds: int = 3600):
        """
        Initialize cache manager
        
        Args:
            max_size: Maximum number of cached entries
            ttl_seconds: Time-to-live for cache entries in seconds
        """
        self.max_size = max_size
        self.ttl_seconds = ttl_seconds
        self.cache: OrderedDict[str, Dict[str, Any]] = OrderedDict()
        self.stats = {
            "hits": 0,
            "misses": 0,
            "evictions": 0,
            "invalidations": 0
        }
    
    def _generate_cache_key(self, filepath: str, analysis_type: str, query: str = "") -> str:
        """Generate a unique cache key for an analysis request"""
        key_string = f"{filepath}:{analysis_type}:{query}"
        return hashlib.md5(key_string.encode()).hexdigest()
    
    def _get_file_mtime(self, filepath: str) -> Optional[float]:
        """Get file modification time"""
        try:
            return os.path.getmtime(filepath)
        except (OSError, FileNotFoundError):
            return None
    
    def _is_entry_valid(self, entry: Dict[str, Any], filepath: str) -> bool:
        """Check if cache entry is still valid"""
        # Check TTL
        if time.time() - entry["timestamp"] > self.ttl_seconds:
            return False
        
        # Check if file has been modified
        current_mtime = self._get_file_mtime(filepath)
        if current_mtime is None:
            return False  # File doesn't exist anymore
        
        if current_mtime != entry.get("file_mtime"):
            return False
        
        return True
    
    def get(self, filepath: str, analysis_type: str, query: str = "") -> Optional[Dict[str, Any]]:
        """
        Retrieve cached analysis result
        
        Args:
            filepath: Path to the analyzed file
            analysis_type: Type of analysis (e.g., 'linter', 'security', 'quality')
            query: Optional query string for context-specific analysis
            
        Returns:
            Cached result if valid, None otherwise
        """
        cache_key = self._generate_cache_key(filepath, analysis_type, query)
        
        if cache_key not in self.cache:
            self.stats["misses"] += 1
            return None
        
        entry = self.cache[cache_key]
        
        # Validate entry
        if not self._is_entry_valid(entry, filepath):
            # Remove invalid entry
            del self.cache[cache_key]
            self.stats["invalidations"] += 1
            self.stats["misses"] += 1
            return None
        
        # Move to end (most recently used)
        self.cache.move_to_end(cache_key)
        self.stats["hits"] += 1
        return entry["result"]
    
    def set(self, filepath: str, analysis_type: str, result: Dict[str, Any], query: str = "") -> None:
        """
        Store analysis result in cache
        
        Args:
            filepath: Path to the analyzed file
            analysis_type: Type of analysis
            result: Analysis result to cache
            query: Optional query string for context-specific analysis
        """
        cache_key = self._generate_cache_key(filepath, analysis_type, query)
        file_mtime = self._get_file_mtime(filepath)
        
        # Evict if cache is full
        if len(self.cache) >= self.max_size and cache_key not in self.cache:
            # Remove least recently used item
            self.cache.popitem(last=False)
            self.stats["evictions"] += 1
        
        # Store new entry
        self.cache[cache_key] = {
            "result": result,
            "timestamp": time.time(),
            "file_mtime": file_mtime,
            "filepath": filepath,
            "analysis_type": analysis_type
        }
        
        # Move to end (most recently used)
        self.cache.move_to_end(cache_key)
    
    def invalidate(self, filepath: Optional[str] = None, analysis_type: Optional[str] = None) -> int:
        """
        Invalidate cache entries
        
        Args:
            filepath: If provided, invalidate entries for this file only
            analysis_type: If provided, invalidate entries of this type only
            
        Returns:
            Number of entries invalidated
        """
        if filepath is None and analysis_type is None:
            # Clear entire cache
            count = len(self.cache)
            self.cache.clear()
            self.stats["invalidations"] += count
            return count
        
        # Invalidate specific entries
        keys_to_remove = []
        for key, entry in self.cache.items():
            if filepath and entry["filepath"] != filepath:
                continue
            if analysis_type and entry["analysis_type"] != analysis_type:
                continue
            keys_to_remove.append(key)
        
        for key in keys_to_remove:
            del self.cache[key]
        
        self.stats["invalidations"] += len(keys_to_remove)
        return len(keys_to_remove)
    
    def clear(self) -> None:
        """Clear all cache entries"""
        self.cache.clear()
        self.stats["invalidations"] += len(self.cache)
    
    def get_stats(self) -> Dict[str, Any]:
        """Get cache statistics"""
        total_requests = self.stats["hits"] + self.stats["misses"]
        hit_rate = (self.stats["hits"] / total_requests * 100) if total_requests > 0 else 0.0
        
        return {
            "hits": self.stats["hits"],
            "misses": self.stats["misses"],
            "evictions": self.stats["evictions"],
            "invalidations": self.stats["invalidations"],
            "hit_rate": round(hit_rate, 2),
            "current_size": len(self.cache),
            "max_size": self.max_size,
            "ttl_seconds": self.ttl_seconds
        }
    
    def get_cache_info(self) -> Dict[str, Any]:
        """Get detailed cache information"""
        entries_by_type = {}
        for entry in self.cache.values():
            analysis_type = entry["analysis_type"]
            entries_by_type[analysis_type] = entries_by_type.get(analysis_type, 0) + 1
        
        return {
            "stats": self.get_stats(),
            "entries_by_type": entries_by_type,
            "entries": [
                {
                    "filepath": entry["filepath"],
                    "analysis_type": entry["analysis_type"],
                    "age_seconds": round(time.time() - entry["timestamp"], 2)
                }
                for entry in self.cache.values()
            ]
        }

