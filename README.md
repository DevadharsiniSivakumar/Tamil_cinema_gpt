# Tamil_cinema_gpt

# 🎬 Tamil Cinema GPT (Local RAG with Ollama)

A lightweight, fully local Retrieval-Augmented Generation (RAG) chatbot built with Python and [Ollama](https://ollama.com/) that answers questions about the history of Tamil cinema using custom text data (`Tamil_cinema.txt`).

---

## ✨ Features
* **100% Local Execution:** Runs locally using Ollama without external API keys.
* **Custom In-Memory Vector Store:** Generates embeddings per line/chunk and retrieves relevant context using pure Python cosine similarity.
* **Streaming Responses:** Streams answers token-by-token in the terminal.

---

## 🛠️ Models Used
* **Language Model:** `hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF:latest`
* **Embedding Model:** `hf.co/CompendiumLabs/bge-base-en-v1.5-gguf:latest`

---

## 📋 Prerequisites
1. **Python 3.10+** installed.
2. **Ollama** installed and running on your machine.
3. Pull the required models via terminal before running the script:
   ```bash
   ollama pull hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF:latest
   ollama pull hf.co/CompendiumLabs/bge-base-en-v1.5-gguf:latest