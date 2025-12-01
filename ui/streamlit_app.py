import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from orchestration.graph import app_graph

# Dummy credentials
_CREDENTIALS = {
    "admin": {"password": "admin123", "role": "admin"},
    "user": {"password": "user123", "role": "user"},
}

def authenticate(username: str, password: str):
    user = _CREDENTIALS.get(username)
    if user and user["password"] == password:
        return user["role"]
    return None

def logout():
    for k in ("logged_in", "username", "role", "messages"):
        if k in st.session_state:
            del st.session_state[k]

def main():
    st.set_page_config(page_title="Telecom Service Assistant", page_icon="📞")

    # -- AUTH HANDLING --
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        st.sidebar.markdown(f"**Signed in as:** {st.session_state.username} ({st.session_state.role})")
        if st.sidebar.button("Logout"):
            logout()
            st.experimental_rerun()
    else:
        st.sidebar.markdown("## Login")
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")
            if submitted:
                role = authenticate(username.strip(), password)
                if role:
                    st.session_state.logged_in = True
                    st.session_state.username = username.strip()
                    st.session_state.role = role
                    # initialize messages on first successful login
                    if "messages" not in st.session_state:
                        st.session_state.messages = []
                    st.experimental_rerun()
                else:
                    st.error("Invalid credentials. Try 'admin/admin123' or 'user/user123'.")

    # Only show app when logged in
    if not st.session_state.logged_in:
        st.title("Please log in to use the Telecom Service Assistant")
        return

    st.title("📞 Telecom Service Assistant")
    st.markdown("Welcome! How can I assist you today? (Billing, Network, Plans, General Info)")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message.type):
            st.markdown(message.content)

    # Chat input
    if prompt := st.chat_input("Type your query here..."):
        # Add user message to history
        st.session_state.messages.append(HumanMessage(content=prompt))
        with st.chat_message("human"):
            st.markdown(prompt)

        # Process with Orchestrator
        with st.spinner("Processing your request..."):
            try:
                initial_state = {"messages": st.session_state.messages}
                result = app_graph.invoke(initial_state)
                
                # Extract response
                # The graph returns the final state. 
                # Depending on the agent, the response might be in 'response' key or appended to messages.
                # Our agents currently return a dict with 'response' key, but the graph state definition 
                # expects 'messages' to be updated or 'response' field.
                # Let's check how agents return data.
                # Agents return {"response": ...}
                # But the node functions return this dict. 
                # LangGraph updates the state with this dict.
                # So state["response"] should have the value.
                
                bot_response = result.get("response", "I'm sorry, I couldn't process that.")
                
                # Add bot message to history
                st.session_state.messages.append(AIMessage(content=bot_response))
                with st.chat_message("ai"):
                    st.markdown(bot_response)
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()
