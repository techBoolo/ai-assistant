# Doc LangChain AI Assistant 🤖

A premium, local AI assistant built with **LangChain**, **Ollama**, and **Streamlit**. This tool provides a professional interface for interacting with local Large Language Models (LLMs) like Llama 3.1.

## ✨ Features

-   **Premium UI**: A sleek, dark-themed web interface with glassmorphism effects.
-   **Local & Private**: All processing happens on your machine via Ollama.
-   **Streaming Responses**: See the AI's thoughts in real-time.
-   **Persistent System Persona**: Easily define and retain the AI's behavior across the conversation.
-   **Conversation History**: Multi-turn dialogue support with memory.
-   **Model Switching**: Change the underlying Ollama model directly from the UI.

## 🚀 Getting Started

### Prerequisites

1.  **Install Ollama**: Download and install from [ollama.com](https://ollama.com/).
2.  **Download a Model**:
    ```bash
    ollama pull llama3.1
    ```
3.  **Install `uv`**:
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

### Installation

1.  Clone the repository:
    ```bash
    git clone <repository-url>
    cd doc-langchain
    ```
2.  Install dependencies:
    ```bash
    uv sync
    ```
3.  Configure your environment:
    Create a `.env` file and specify your default model:
    ```bash
    echo "LLM=llama3.1" > .env
    ```

## 🛠️ Usage

### Run the Web UI (Recommended)
```bash
uv run streamlit run app.py
```

### Run the CLI
```bash
uv run python main.py
```

## 📂 Project Structure

-   `app.py`: The main Streamlit web application.
-   `main.py`: The logic-heavy CLI application.
-   `project/`: Contains specifications, plans, and the project roadmap.
-   `pyproject.toml`: Dependency and project management via `uv`.

## 📜 License
MIT
