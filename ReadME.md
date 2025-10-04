# LangGraph Complete Course Implementation 🚀

This repository contains the complete code implementation of the "LangGraph Complete Course for Beginners" by **LangChain**, adapted to run entirely with **locally hosted Large Language Models (LLMs)** using **Ollama**.

## 💻 Local Model and Hardware Configuration

This project is configured to run efficiently on machines with limited resources, such as systems with **4GB VRAM and 8GB RAM**.

| Component | Model Used (Ollama) | Purpose |
| :--- | :--- | :--- |
| **LLM** | `qwen3:1.7b` | Core generation and reasoning |
| **Embeddings** | `qwen3-embedding:0.6b` | Text vectorization for RAG |

-----

## ⚙️ Prerequisites

You must have the following installed and running locally:

1.  **Python 3.10+**
2.  **Ollama:** The server for running local models.
3.  **Local LLM and Embedding Models:** Download the required models via Ollama.

### Ollama Setup

Open your terminal and pull the two necessary models:

```bash
ollama pull qwen3:1.7b
ollama pull qwen3-embedding:0.6b
```

**Note:** Ensure the Ollama server is running in the background before executing any Python code.
