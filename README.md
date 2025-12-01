# Telecom GenAI Service Assistant

A comprehensive multi-agent AI system designed to handle various telecom customer service scenarios. This project orchestrates multiple specialized AI frameworks to provide a unified support experience.

## 🏗️ Architecture

The system uses a **LangGraph** orchestrator to route user queries to the most appropriate specialized agent:

*   **🧠 Orchestrator (LangGraph)**: The central brain that analyzes user intent and routes tasks.
*   **💰 Billing Agent (CrewAI)**: A team of agents dedicated to resolving complex billing inquiries and explaining charges.
*   **📡 Network Support (AutoGen)**: A conversational multi-agent system for diagnosing and troubleshooting network connectivity issues.
*   **📱 Plan Recommendations (LangChain)**: Analyzes user usage patterns to suggest the most suitable mobile plans.
*   **📚 Knowledge Base (LlamaIndex)**: A RAG (Retrieval-Augmented Generation) system for answering FAQs and technical questions.

## 🛠️ Tech Stack

*   **Orchestration**: `langgraph`
*   **Agents**: `crewai`, `pyautogen`, `langchain`, `llama-index`
*   **UI**: `streamlit`
*   **LLM Provider**: `openai` (via `langchain-openai`, `llama-index-llms-openai`)
*   **Vector Store**: `chromadb`

## 🚀 Getting Started

### Prerequisites

*   Python 3.10+
*   OpenAI API Key

### Installation

1.  Clone the repository.
2.  Create a virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Set up your environment variables:
    *   Create a `.env` file in the root directory.
    *   Add your API key: `OPENAI_API_KEY=your_key_here`

### Running the Application

Start the Streamlit interface:

```bash
streamlit run app.py
```

## 💡 Usage Examples

*   **Billing**: "Why is my bill higher this month?"
*   **Network**: "I can't get 5G signal in my basement."
*   **Plans**: "Recommend a plan for a family of 4 with high data usage."
*   **General**: "How do I activate international roaming?"
