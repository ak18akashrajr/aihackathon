from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.openai import OpenAI
from config.config import Config
import os

# Configure Global Settings
Settings.llm = OpenAI(model=Config.MODEL_NAME, api_key=Config.OPENAI_API_KEY)

# Global index variable to load once
_index = None

def get_index():
    global _index
    if _index is None:
        documents_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "documents")
        if not os.path.exists(documents_path):
            os.makedirs(documents_path)
            return None
            
        documents = SimpleDirectoryReader(documents_path).load_data()
        _index = VectorStoreIndex.from_documents(documents)
    return _index

def process_knowledge_query(state):
    """
    Process knowledge queries using LlamaIndex.
    """
    query = state["messages"][-1].content
    
    index = get_index()
    if not index:
        return {"response": "Knowledge base is empty or not found."}
        
    query_engine = index.as_query_engine()
    response = query_engine.query(query)
    
    return {"response": str(response)}
