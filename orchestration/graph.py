from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config.config import Config
from orchestration.state import AgentState
from agents.billing_agents import process_billing_query
from agents.network_agents import process_network_query
from agents.service_agents import process_service_query
from agents.knowledge_agents import process_knowledge_query

# Initialize LLM
llm = ChatOpenAI(
    model=Config.MODEL_NAME,
    temperature=0,
    api_key=Config.OPENAI_API_KEY
)

# Router Prompt
ROUTER_TEMPLATE = """
You are an intelligent router for a telecom customer service system. 
Analyze the user's query and classify it into one of the following categories:

1. BILLING: Questions about bills, charges, payments, or account balance.
2. NETWORK: Reports of signal issues, dropped calls, slow internet, or coverage problems.
3. SERVICE: Requests for plan recommendations, changing plans, or new services.
4. KNOWLEDGE: General questions about how to do things, technical support, FAQs, or policies.

Return ONLY the category name (BILLING, NETWORK, SERVICE, or KNOWLEDGE).

User Query: {query}
"""

router_prompt = ChatPromptTemplate.from_template(ROUTER_TEMPLATE)
router_chain = router_prompt | llm | StrOutputParser()

def router_node(state: AgentState):
    """Decides which agent to route the query to."""
    messages = state["messages"]
    last_message = messages[-1]
    query = last_message.content
    
    category = router_chain.invoke({"query": query})
    return {"next_step": category.strip()}

def billing_node(state: AgentState):
    return process_billing_query(state)

def network_node(state: AgentState):
    return process_network_query(state)

def service_node(state: AgentState):
    return process_service_query(state)

def knowledge_node(state: AgentState):
    return process_knowledge_query(state)

# Build the Graph
workflow = StateGraph(AgentState)

workflow.add_node("router", router_node)
workflow.add_node("billing", billing_node)
workflow.add_node("network", network_node)
workflow.add_node("service", service_node)
workflow.add_node("knowledge", knowledge_node)

workflow.set_entry_point("router")

workflow.add_conditional_edges(
    "router",
    lambda x: x["next_step"],
    {
        "BILLING": "billing",
        "NETWORK": "network",
        "SERVICE": "service",
        "KNOWLEDGE": "knowledge"
    }
)

workflow.add_edge("billing", END)
workflow.add_edge("network", END)
workflow.add_edge("service", END)
workflow.add_edge("knowledge", END)

app_graph = workflow.compile()
