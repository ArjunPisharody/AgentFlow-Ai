# 🤖 AgentFlow AI

**AgentFlow AI** is a multi-agent autonomous research assistant that transforms a single user query into a comprehensive research report using a collaborative AI workflow.

Built with **LangGraph**, **LangChain**, **Google Gemini**, and **DDGS Search**, AgentFlow AI demonstrates how multiple AI agents can work together to plan, research, write, and review content autonomously.

---

## 🚀 Features

* Multi-Agent Architecture
* Autonomous Research Planning
* Real-Time Web Search
* AI-Powered Report Generation
* Report Review & Refinement
* LangGraph Workflow Orchestration
* Streamlit-Based User Interface
* Automated Research Report Creation

---

## 🏗️ System Architecture


User Query
     │
     ▼
Planner Agent
     │
     ▼
Research Agent
     │
     ▼
Writer Agent
     │
     ▼
Reviewer Agent
     │
     ▼
Final Research Report

### Agent Responsibilities

#### 🧠 Planner Agent

Breaks a research topic into multiple focused research tasks.

#### 🔍 Research Agent

Performs real-time web searches and gathers relevant information.

#### ✍️ Writer Agent

Synthesizes collected information into a structured research report.

#### ✅ Reviewer Agent

Improves clarity, grammar, readability, and professional presentation.

---

## 🛠️ Tech Stack

### AI & Agent Frameworks

* LangGraph
* LangChain
* Google Gemini API

### Search & Retrieval

* DDGS Search

### Backend

* Python

### Frontend

* Streamlit

### Utilities

* Python Dotenv

---

## 📂 Project Structure


AgentFlow-AI/
│
├── agents/
│   ├── planner.py
│   ├── researcher.py
│   ├── writer.py
│   └── reviewer.py
│
├── reports/
│
├── graph_workflow.py
├── run_graph.py
├── app.py
├── config.py
├── requirements.txt



---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/agentflow-ai.git

cd agentflow-ai
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## ▶️ Running the Project

### Terminal Version

```bash
python run_graph.py
```

Example Input:

```text
History of Agentic AI
```

Example Output:

```text
Comprehensive research report including:
- Executive Summary
- Key Findings
- Benefits
- Challenges
- Future Trends
- Conclusion
```

### Streamlit Version

```bash
streamlit run app.py
```

---

## 📸 Screenshots

### Home Screen

Add screenshot here

### Generated Report

Add screenshot here

---

## 🎯 Learning Outcomes

This project helped demonstrate practical experience with:

* Agentic AI Systems
* Multi-Agent Workflows
* LangGraph Orchestration
* Prompt Engineering
* AI-Assisted Research
* Report Generation Pipelines
* LLM Integration
* Autonomous Task Decomposition

---

## 🔮 Future Improvements

* FAISS Vector Database Integration
* Retrieval-Augmented Generation (RAG)
* PDF Report Export
* Citation Generation
* Multi-Model Support
* User Authentication
* Research History Dashboard

---

## 👨‍💻 Author

Arjun Pisharody

Computer Science Engineering Student

Interested in:

* Generative AI
* Agentic AI
* Prompt Engineering
* AI Applications
* Machine Learning

---

## ⭐ Acknowledgements

* LangGraph
* LangChain
* Google Gemini
* Streamlit
* DDGS Search

```
```
