
# 🤖 AI Marketing Agent

A RAG-based AI Marketing Assistant that helps businesses create customized marketing strategies, advertisements, social media content, SEO ideas, email campaigns, and professional marketing reports.

---

## ✨ Features

- 🤖 AI-powered marketing assistant
- 🧠 Retrieval-Augmented Generation (RAG)
- 📄 PDF/TXT document upload
- 🔎 Semantic search using FAISS
- 🏢 Business profile configuration
- 🎯 Multiple marketing tasks
- 💬 Conversation memory
- 📜 Campaign history
- 📂 Saved campaign management
- 🗑 Campaign deletion
- ➕ New campaign creation
- 📄 Professional PDF report generation
- 💾 SQLite campaign database
- 🖥️ Streamlit frontend
- ⚡ FastAPI backend
- 🦙 Local LLM using Ollama

---

## 🎯 Marketing Tasks

The AI Marketing Agent currently supports:

- General Marketing Strategy
- Facebook Ad Generator
- Instagram Content Creator
- SEO Blog Writer
- 30-Day Content Calendar
- Email Campaign Writer

---

## 🧠 RAG System

The application uses a Retrieval-Augmented Generation (RAG) architecture.

Users can upload business-related PDF or TXT documents. The documents are processed and converted into vector embeddings.

When a user asks a question:

1. The user query is sent to the FastAPI backend.
2. Relevant information is retrieved from the FAISS vector database.
3. Retrieved document context is combined with the user's request.
4. The context is passed to the local LLM through Ollama.
5. The generated response is returned to the Streamlit frontend.

This allows the AI assistant to generate responses based on the business's own knowledge base.

---

## 🏗️ System Architecture

```text
                ┌─────────────────────────┐
                │   Streamlit Frontend    │
                │                         │
                │ Business Profile        │
                │ Marketing Tasks         │
                │ Campaign History        │
                └────────────┬────────────┘
                             │
                             │ HTTP Request
                             ▼
                ┌─────────────────────────┐
                │     FastAPI Backend     │
                │                         │
                │       /ask Endpoint     │
                └────────────┬────────────┘
                             │
                             ▼
                ┌─────────────────────────┐
                │      RAG Pipeline       │
                │                         │
                │ Query → FAISS Search    │
                │ Relevant Documents      │
                └────────────┬────────────┘
                             │
                             ▼
                ┌─────────────────────────┐
                │       Ollama LLM        │
                │        llama3.2         │
                └────────────┬────────────┘
                             │
                             ▼
                ┌─────────────────────────┐
                │  Generated Marketing    │
                │       Response          │
                └─────────────────────────┘
🛠️ Technologies Used
Python
Streamlit
FastAPI
LangChain
FAISS
HuggingFace Embeddings
Ollama
Llama 3.2
SQLite
Requests
ReportLab
📁 Project Structure
rag-doc-bot/
│
├── app/
│   └── vectorstore.py
│
├── backend/
│   └── ...
│
├── data/
│   └── docs/
│
├── main.py
├── streamlit_app.py
├── database.py
├── pdf_generator.py
├── test_retriever.py
├── requirements.txt
├── .gitignore
└── README.md
⚙️ Installation
1. Clone the Repository
git clone https://github.com/YOUR_USERNAME/ai-marketing-agent.git
cd ai-marketing-agent
Replace YOUR_USERNAME with your GitHub username.
2. Install Dependencies
pip install -r requirements.txt
3. Install and Configure Ollama
Install Ollama and download the required model:
ollama pull llama3.2
Make sure Ollama is running before starting the application.
4. Start the FastAPI Backend
Run:
uvicorn main:app --reload
The backend will run locally and expose the /ask endpoint used by the Streamlit application.
5. Start the Streamlit Frontend
Open another terminal and run:
python -m streamlit run streamlit_app.py
The application will open in your browser.
🔄 Application Workflow
Business Profile
       ↓
Marketing Task
       ↓
User Request
       ↓
FastAPI Backend
       ↓
FAISS Retrieval
       ↓
Relevant Business Context
       ↓
Ollama LLM
       ↓
AI Marketing Response
       ↓
Campaign Database
       ↓
PDF Report
📄 PDF Marketing Reports
The application can generate downloadable PDF marketing reports from AI-generated campaigns.
The report can include:
Business information
Business type
Target audience
Marketing goal
Selected marketing task
Generated marketing strategy
📜 Campaign Management
Generated campaigns are stored in a local SQLite database.
Users can:
Create new campaigns
View campaign history
Open saved campaigns
Delete campaigns
Start a new campaign
Download campaign reports
📚 Knowledge Base
Businesses can upload their own:
PDF documents
TXT documents
These documents are used as the application's knowledge base.
The system retrieves relevant information from the uploaded documents before generating an answer.
🔐 Security
Sensitive files are excluded from version control using .gitignore.
The following types of files should not be committed:
Environment variables
API keys
Passwords
Local databases
FAISS vector database
Private business documents
Generated PDF reports
Never commit sensitive credentials or private client information to GitHub.
🚀 Future Improvements
Planned improvements may include:
📊 Marketing analytics dashboard
👤 User authentication
🏢 Multi-business workspaces
☁️ Cloud deployment
📈 Advanced campaign analytics
🤖 Additional marketing automation
📅 Scheduled campaigns
🌐 Online LLM/API support
📱 Responsive interface improvements
🎯 Project Goal
The goal of this project is to provide businesses with an AI-powered marketing assistant that can understand business-specific information, generate practical marketing strategies, manage campaigns, and produce professional reports.
👩‍💻 Author
Developed as an AI/RAG application focused on practical business marketing automation.

