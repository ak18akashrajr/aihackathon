from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from config.config import Config

# Initialize LLM
llm = ChatOpenAI(
    model=Config.MODEL_NAME,
    temperature=0.2,
    api_key=Config.OPENAI_API_KEY
)

PLAN_INFO = """
Available Plans:
1. Basic Plan: $20/month, 5GB Data, Unlimited Talk/Text.
2. Standard Plan: $40/month, 20GB Data, Unlimited Talk/Text, International Calling to US/Canada.
3. Premium Plan: $60/month, Unlimited Data, Unlimited Talk/Text, Global Roaming, Netflix Subscription.
4. Family Plan: $100/month, Shared Unlimited Data for 4 lines, All Premium features.
"""

SERVICE_TEMPLATE = """
You are a helpful telecom sales representative.
Based on the user's needs, recommend the best plan from the following list:

{plan_info}

Explain WHY you recommended the plan and how it fits their needs.
If the user's needs are unclear, ask clarifying questions.

User Query: {query}
"""

prompt = ChatPromptTemplate.from_template(SERVICE_TEMPLATE)
chain = prompt | llm | StrOutputParser()

def process_service_query(state):
    """
    Process service recommendation queries using LangChain.
    """
    query = state["messages"][-1].content
    
    response = chain.invoke({
        "plan_info": PLAN_INFO,
        "query": query
    })
    
    return {"response": response}
