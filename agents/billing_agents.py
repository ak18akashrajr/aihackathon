from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI
from config.config import Config

# Initialize LLM
llm = ChatOpenAI(
    model=Config.MODEL_NAME,
    temperature=0.2,
    api_key=Config.OPENAI_API_KEY
)

def process_billing_query(state):
    """
    Process billing queries using CrewAI.
    """
    query = state["messages"][-1].content

    # Define Agents
    billing_specialist = Agent(
        role='Billing Specialist',
        goal='Analyze customer bills and explain charges clearly',
        backstory='You are an expert in telecom billing systems. You can explain complex charges in simple terms.',
        verbose=True,
        allow_delegation=False,
        llm=llm
    )

    customer_support_manager = Agent(
        role='Customer Support Manager',
        goal='Ensure the customer receives a polite and comprehensive answer',
        backstory='You oversee the billing team and ensure all responses are empathetic and accurate.',
        verbose=True,
        allow_delegation=True,
        llm=llm
    )

    # Define Tasks
    analysis_task = Task(
        description=f'Analyze the following billing query and identify the key issues: "{query}"',
        agent=billing_specialist,
        expected_output="A detailed analysis of the billing query."
    )

    response_task = Task(
        description=f'Draft a helpful and polite response to the customer based on the analysis of: "{query}"',
        agent=customer_support_manager,
        expected_output="A final response string to be sent to the customer."
    )

    # Create Crew
    billing_crew = Crew(
        agents=[billing_specialist, customer_support_manager],
        tasks=[analysis_task, response_task],
        verbose=True,
        process=Process.sequential
    )

    # Execute
    result = billing_crew.kickoff()
    
    return {"response": str(result)}
