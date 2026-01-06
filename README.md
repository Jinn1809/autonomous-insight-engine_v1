# Autonomous Insight Engine 🧠

A stateful, multi-agent AI research system that plans, researches, writes, and critiques reports autonomously. Built with **LangGraph**, **FastAPI**, and **Streamlit**.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## 🚀 Features

*   **Multi-Agent Architecture**: Orchestrates specialized agents (Planner, Researcher, Writer, Critic) using LangGraph.
*   **Autonomous Research**: Performs live web searches using Tavily API to gather real-time information.
*   **Reflection & Critique**: Self-correcting loop where a "Critic" agent reviews drafts for accuracy and quality.
*   **Long-Term Memory (RAG)**: Uses ChromaDB to store and retrieve past reports, allowing the system to learn from previous work.
*   **Full-Stack Application**:
    *   **Backend**: FastAPI for a robust, scalable REST API.
    *   **Frontend**: Streamlit UI for an interactive user experience.
*   **Human-in-the-Loop**: Optional approval step ensures quality control before finalization.

## 🛠️ Tech Stack

*   **Orchestration**: LangChain, LangGraph
*   **LLMs**: OpenAI GPT-4o / GPT-3.5-turbo
*   **Web Search**: Tavily API
*   **Database**: ChromaDB (Vector Store)
*   **Backend**: FastAPI
*   **Frontend**: Streamlit

## 📂 Project Structure

```bash
autonomous-insight-engine/
├── agents/           # Agent definitions (Planner, Researcher, Writer, Critic)
├── api/              # FastAPI backend application
├── graph/            # LangGraph workflow orchestration
├── memory/           # Vector store (ChromaDB) and state management
├── schemas/          # Pydantic models for data validation
├── tools/            # External tools (Web Search)
├── ui/               # Streamlit frontend application
├── main.py           # CLI entry point
└── requirements.txt  # Project dependencies
```

## ⚡ Getting Started

### Prerequisites

*   Python 3.10+
*   OpenAI API Key
*   Tavily API Key

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/autonomous-insight-engine.git
    cd autonomous-insight-engine
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables**:
    Create a `.env` file in the root directory:
    ```env
    OPENAI_API_KEY=your_openai_key
    TAVILY_API_KEY=your_tavily_key
    ```

### Usage

#### Option 1: Full-Stack App (Recommended)

1.  **Start the Backend API**:
    ```bash
    python -m api.app
    ```
2.  **Start the Frontend UI** (in a new terminal):
    ```bash
    python -m streamlit run ui/app.py
    ```
3.  Open your browser to `http://localhost:8501`.

#### Option 2: CLI Mode

Run the system directly in your terminal:
```bash
python main.py
```

## 🧠 Architecture

```mermaid
graph TD
    User[User Request] --> Planner
    Planner -->|Plan| Researcher
    Researcher -->|Data| Writer
    Writer -->|Draft| Critic
    Critic -->|Feedback| Writer
    Critic -->|Approved| Human{Human Approval}
    Human -->|Yes| Memory[ChromaDB]
    Human -->|No| Writer
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
=======
# autonomous-insight-engine_v1

