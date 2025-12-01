import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from orchestration.graph import app_graph
from langchain_core.messages import HumanMessage

def test_query(query, expected_category=None):
    print(f"\n--- Testing Query: '{query}' ---")
    try:
        initial_state = {"messages": [HumanMessage(content=query)]}
        result = app_graph.invoke(initial_state)
        
        response = result.get("response", "No response found")
        next_step = result.get("next_step", "Unknown")
        
        print(f"Routed to: {next_step}")
        print(f"Response: {response}")
        
        if expected_category and next_step != expected_category:
            print(f"WARNING: Expected routing to {expected_category}, but got {next_step}")
            
    except Exception as e:
        print(f"ERROR: {str(e)}")

if __name__ == "__main__":
    # Test Billing
    test_query("Why is my bill so high this month?", "BILLING")
    
    # Test Network
    test_query("I have no signal in my kitchen.", "NETWORK")
    
    # Test Service
    test_query("I need a plan with unlimited data.", "SERVICE")
    
    # Test Knowledge
    test_query("How do I enable roaming?", "KNOWLEDGE")
