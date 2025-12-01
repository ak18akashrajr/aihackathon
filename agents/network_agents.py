import autogen
from config.config import Config

def process_network_query(state):
    """
    Process network troubleshooting queries using AutoGen.
    """
    query = state["messages"][-1].content

    config_list = [
        {
            "model": Config.MODEL_NAME,
            "api_key": Config.OPENAI_API_KEY,
        }
    ]

    # Define Assistant Agent
    assistant = autogen.AssistantAgent(
        name="Network_Support_Specialist",
        llm_config={"config_list": config_list},
        system_message="You are a helpful network support specialist. You help users troubleshoot internet and signal issues. Be concise and guide them step-by-step."
    )

    # Define User Proxy Agent
    user_proxy = autogen.UserProxyAgent(
        name="User_Proxy",
        human_input_mode="NEVER",
        max_consecutive_auto_reply=1,
        is_termination_msg=lambda x: x.get("content", "").rstrip().endswith("TERMINATE"),
        code_execution_config=False,
    )

    # Initiate Chat
    # We wrap this in a try-except block or handle output capturing if needed.
    # For simplicity, we'll return the last message from the chat history.
    
    chat_res = user_proxy.initiate_chat(
        assistant,
        message=query,
        summary_method="last_msg"
    )

    return {"response": str(chat_res.summary)}
