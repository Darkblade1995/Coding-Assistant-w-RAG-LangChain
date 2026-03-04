Coding Assistant with RAG & LangChain

This project implements a Retrieval-Augmented Generation (RAG) coding assistant using LangChain, Groq LLMs, HuggingFace embeddings, and AstraDB as the vector database.

The assistant can:

Fetch a GitHub repository README

Store it in a vector database

Retrieve relevant context

Answer questions about the repository

Save notes locally

🚀 Features

✅ GitHub README ingestion

✅ Vector search with AstraDB

✅ HuggingFace sentence embeddings

✅ Groq LLM integration

✅ Tool-calling agent with LangChain

✅ Local note saving tool

✅ Interactive CLI loop

🧠 Architecture Overview

README is fetched from GitHub API

Content is embedded using HuggingFace

Documents are stored in AstraDB

Agent retrieves relevant chunks

Groq LLM generates the final answer

📦 Requirements

Install dependencies:

pip install python-dotenv requests langchain langchain-groq \
langchain-huggingface langchain-astradb sentence-transformers
🔐 Environment Variables

Create a .env file:

GITHUB_TOKEN=your_github_token
ASTRA_DB_API_ENDPOINT=your_endpoint
ASTRA_DB_APPLICATION_TOKEN=your_token
ASTRA_DB_KEYSPACE=your_keyspace
🧩 Project Structure
project/
│
├── main.py
├── github.py
├── note.py
├── notes.txt
└── .env
⚙️ How It Works
1. Connect to Vector Store

The system uses:

HuggingFace model: sentence-transformers/all-MiniLM-L6-v2

AstraDB collection: github

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
2. Optional README Update

At startup, the program asks:

Do you want to update the readme? (y/N):

If yes:

Fetches README from GitHub

Deletes old collection

Re-embeds and stores documents

3. Retrieval Tool

The retriever is wrapped as a LangChain tool:

retriever_tool = create_retriever_tool(
    retriever,
    "github_search",
    "Search for information about the readme..."
)

⚠️ The agent is instructed to call this tool only once.

4. Agent Behavior

System prompt rules:

Use github_search exactly once

Answer immediately after retrieval

Be concise and direct

Maximum iterations: 3

5. Notes Tool

The assistant can save notes locally:

@tool
def note_tool(note):

Notes are appended to:

notes.txt
▶️ Running the Assistant

Run:

python main.py

Then ask:

Ask a question about Github Readme (q to quit):

Example:

What does this project do?
🧪 Example Flow
User question
   ↓
Retriever tool
   ↓
Relevant README chunk
   ↓
Groq LLM
   ↓
Final answer
🛠️ Customization Ideas

You can easily extend this project:

🔹 Chunk the README for better retrieval

🔹 Add memory to the agent

🔹 Support multiple repositories

🔹 Add streaming responses

🔹 Build a web UI (Streamlit/React)

🔹 Add reranking

🔹 Increase k for broader context

⚠️ Known Limitations

Currently retrieves only top-1 chunk (k=1)

README is stored as a single document

No chunking strategy implemented

No conversational memory

Depends on external APIs

🔮 Future Improvements

Recommended upgrades for production:

Document chunking

Hybrid search (BM25 + vectors)

Caching layer

Async requests

Better error handling

Multi-repo indexing


Author: Luis Fernando Agamez Atehortua
Software Engineer