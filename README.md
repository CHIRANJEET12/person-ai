🧠 Personal AI System

A local personal AI assistant that runs your own AI models and learns how you think, work, and interact over time.

This project focuses on building a true personal AI, not just a chatbot or a RAG system. The goal is to create an AI that gradually becomes an extension of your thinking process.

🚀 Project Overview

This project builds a local AI system with:

🧠 AI Brain – reasoning and response generation

⚡ FastAPI Backend – API for communication

💬 Streamlit UI – chat interface

🦙 Local LLMs via Ollama – private and offline AI models

Unlike traditional AI apps, this system is designed to eventually:

Learn user preferences

Understand workflows

Build a persistent personality

Act as a personal thinking assistant

🏗️ Architecture
User
 │
 ▼
Streamlit Chat UI
 │
 ▼
FastAPI Backend
 │
 ▼
AI Brain (LangChain Agent)
 │
 ▼
Local LLM (Ollama)
📂 Project Structure
person-ai/
│
├── server/
│   ├── brain.py        # AI reasoning logic
│   ├── main.py         # FastAPI server
│   └── config.py       # model + system settings
│
├── client/
│   └── client.py       # Streamlit chat UI
│
├── .venv
│
└── README.md

⚙️ Tech Stack

Python

LangChain Agents

Ollama (Local LLMs)

FastAPI

Streamlit

Pydantic

🧠 Core Concept

Most AI assistants today are:

stateless

tool-based

retrieval-based

This project aims to build a system that:

✔ Maintains context
✔ Develops memory
✔ Understands the user
✔ Becomes a thinking companion

Future features may include:

Long-term memory

Personal knowledge graph

Habit learning

Autonomous task execution

🛠 Installation
1️⃣ Clone the repo
git clone https://github.com/yourusername/person-ai.git
cd person-ai
2️⃣ Create environment

If using uv:

uv venv

Activate:

source .venv/Scripts/activate
3️⃣ Install dependencies
pip install fastapi
pip install streamlit
pip install langchain
pip install langchain-ollama
pip install uvicorn
4️⃣ Install Ollama

Download:

https://ollama.com

Pull a model:

ollama pull llama3
▶️ Running the App
Start backend
cd server
uvicorn main:app --reload

Server runs at:

http://127.0.0.1:8000
Start frontend
cd client
streamlit run client.py
📡 API
POST /chat

Request:

{
  "message": "Hello AI"
}

Response:

{
  "response": "Hello! How can I help?"
}
🧩 Current Features

Local LLM integration

FastAPI backend

Streamlit chat interface

LangChain agent setup

🔮 Future Roadmap

Planned improvements:

Persistent memory

Tool usage

Self-learning profiles

Personal task automation

Voice interface

Multi-agent architecture

⚠️ Note

This project is experimental and focused on exploring the idea of a true personal AI system.

👨‍💻 Author

Chiranjeet Dwivedy

AI & ML enthusiast exploring local AI systems and autonomous agents.