"""
Semantic Memory for LangChain Agents
"""

from typing import List, Dict, Any
import os


class SemanticMemory:
    """Semantic memory for learning from analysis patterns"""
    
    def __init__(self, ollama_client, persist_directory: str = "./memory_db"):
        self.ollama_client = ollama_client
        self.persist_directory = persist_directory
        self.memory_store = {}
        
        # Create directory if it doesn't exist
        os.makedirs(persist_directory, exist_ok=True)
        
        # Try to initialize vector store if available
        try:
            from langchain.memory import VectorStoreRetrieverMemory
            from langchain.vectorstores import Chroma
            from langchain.embeddings import OllamaEmbeddings
            
            self.embeddings = OllamaEmbeddings(model="nomic-embed-text")
            self.vectorstore = Chroma(
                embedding_function=self.embeddings,
                persist_directory=persist_directory
            )
            self.memory = VectorStoreRetrieverMemory(
                retriever=self.vectorstore.as_retriever(),
                memory_key="analysis_history"
            )
            self.vector_store_available = True
        except ImportError:
            # Fallback to simple memory store
            self.vector_store_available = False
            self.memory = None
    
    def store_analysis(self, filepath: str, analysis_result: Dict[str, Any]):
        """Store analysis result in semantic memory"""
        if self.vector_store_available and self.memory:
            try:
                memory_content = f"""
                File: {filepath}
                Issues Found: {len(analysis_result.get('issues', []))}
                Quality Score: {analysis_result.get('quality_score', 0)}
                Recommendations: {', '.join(analysis_result.get('recommendations', []))}
                """
                
                self.memory.save_context(
                    {"input": f"Analysis of {filepath}"},
                    {"output": memory_content}
                )
            except Exception as e:
                print(f"Error storing in vector memory: {e}")
                self._store_simple(filepath, analysis_result)
        else:
            self._store_simple(filepath, analysis_result)
    
    def _store_simple(self, filepath: str, analysis_result: Dict[str, Any]):
        """Store analysis in simple memory store"""
        key = f"analysis_{filepath}"
        self.memory_store[key] = {
            "filepath": filepath,
            "analysis_result": analysis_result,
            "timestamp": self._get_timestamp()
        }
    
    def get_similar_analyses(self, filepath: str, k: int = 3) -> List[Dict]:
        """Get similar analyses from memory"""
        if self.vector_store_available and self.memory:
            try:
                similar_docs = self.memory.retriever.get_relevant_documents(
                    f"Analysis of {filepath}"
                )
                return [doc.metadata for doc in similar_docs[:k]]
            except Exception as e:
                print(f"Error retrieving from vector memory: {e}")
                return self._get_similar_simple(filepath, k)
        else:
            return self._get_similar_simple(filepath, k)
    
    def _get_similar_simple(self, filepath: str, k: int = 3) -> List[Dict]:
        """Get similar analyses from simple memory store"""
        # Simple similarity based on file extension and basic patterns
        file_ext = os.path.splitext(filepath)[1]
        similar = []
        
        for key, value in self.memory_store.items():
            if file_ext in key or file_ext in value.get('filepath', ''):
                similar.append(value)
                if len(similar) >= k:
                    break
        
        return similar
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()



