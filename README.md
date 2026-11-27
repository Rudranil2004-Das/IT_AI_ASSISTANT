# 🤖 AI-Powered IT Helpdesk Assistant

<p align="center">
  <strong>An intelligent IT support assistant built with Python, Flet, Ollama, and SQLite.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/UI-Flet-7C3AED?style=for-the-badge" />
  <img src="https://img.shields.io/badge/AI-Ollama-black?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
</p>

---

## 📌 Project Overview

The **AI-Powered IT Helpdesk Assistant** is an intelligent desktop application designed to simplify internal IT support operations through natural-language conversations.

Instead of manually searching employee records, contacting IT personnel, or navigating support systems, users can interact with an AI assistant to get help with common IT-related issues.

Built using **Python and Flet**, the application combines a conversational interface with a locally running Large Language Model (LLM) through **Ollama**.

What makes this project more than a traditional chatbot is its ability to execute Python functions through AI tool calling. These functions interact directly with an SQLite database to retrieve employee laptop information, create support tickets, and check existing ticket statuses.

The goal is to demonstrate how LLMs, function calling, Python backend logic, and database operations can work together to create a practical AI-powered support system.

## ✨ Key Features

### 🧠 AI-Powered Conversational Assistant
- Natural-language interaction with an AI IT support assistant.
- Locally hosted LLM integration using Ollama.
- Context-aware conversations with message history.
- AI tool calling for executing actual Python functions.
- Helpful responses to common IT-related questions.

### 💻 Employee Laptop Information
Employees can retrieve their assigned laptop information by providing their employee ID.

Information includes:
- Employee ID
- Employee name
- Department
- Laptop brand
- Laptop model
- Serial number
- Laptop status

The assistant retrieves this information from the SQLite database instead of generating fictional employee records.

### 🎫 Automated IT Support Tickets
Users can create IT support tickets through natural-language conversations.

Features include:
- Capture employee ID.
- Understand the reported technical issue.
- Create tickets through backend Python functions.
- Assign ticket priority.
- Store ticket information in SQLite.
- Generate unique ticket IDs.
- Return the actual ticket creation result.

Supported priority levels:
- 🔵 Low
- 🟡 Medium
- 🔴 High

### 🔍 Ticket Status Tracking
Users can ask the assistant to check an existing support ticket.

The application retrieves the corresponding record and provides:
- Ticket ID
- Employee ID
- Issue description
- Priority
- Current status
- Creation date

### 🗄️ SQLite Database Integration
- Persistent employee records.
- Persistent IT support tickets.
- Database-backed employee lookup.
- Ticket creation and status retrieval.
- Automatic database initialization.
- Structured relational data storage.

### 🎨 Flet-Based User Interface
- Modern dark-themed interface.
- Conversational chat layout.
- Sidebar navigation.
- Quick suggestion prompts.
- User and AI message separation.
- Interactive message input.
- Loading feedback during AI processing.

---

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Flet | Desktop user interface |
| Ollama | Local LLM runtime |
| Llama 3.x | AI language model |
| SQLite | Persistent database |
| JSON | Tool arguments and responses |
| Python Threading / Asyncio | Non-blocking AI processing |

---

## 🏗️ Project Architecture

```text
                 USER
                  |
                  ▼
          ┌───────────────┐
          │  Flet UI      │
          │  Chat Window  │
          └───────┬───────┘
                  |
                  ▼
          ┌───────────────┐
          │  AI Agent     │
          │  Ollama       │
          └───────┬───────┘
                  |
           Tool Calling
                  |
          ┌───────┴────────┐
          ▼                ▼
 ┌────────────────┐  ┌────────────────┐
 │ Laptop Lookup  │  │ Ticket Tools   │
 │                │  │                │
 │ Employee Data  │  │ Create Ticket  │
 │                │  │ Check Status   │
 └────────┬───────┘  └────────┬───────┘
          |                   |
          └─────────┬─────────┘
                    ▼
             ┌────────────┐
             │  SQLite    │
             │  Database  │
             └────────────┘
```

---

## 📂 Project Structure

```text
IT_AI_ASSISTANT/
│
├── codes/
│   │
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── requirements.txt
│   ├── helpdesk.db
│   │
│   ├── services/
│   │   └── ai_agent.py
│   │
│   └── tools/
│       └── helpdesk_tools.py
│
└── README.md
```

### Important Files

| File | Responsibility |
|---|---|
| `main.py` | Flet application and chat interface |
| `config.py` | Application configuration and database settings |
| `database.py` | SQLite connection, table creation, and initialization |
| `services/ai_agent.py` | Ollama integration, AI instructions, and tool-calling workflow |
| `tools/helpdesk_tools.py` | Employee lookup and support ticket operations |
| `helpdesk.db` | SQLite database containing employee and ticket records |

---

## LIVE Images

<img width="1892" height="1000" alt="image" src="https://github.com/user-attachments/assets/b344fcba-97f5-4c2d-aa9b-7841318a1b6a" />



## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Rudranil2004-Das/IT_AI_ASSISTANT.git
```

Navigate into the project directory:

```bash
cd IT_AI_ASSISTANT/codes
```

### 2. Create a Virtual Environment

Using Python:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and Configure Ollama

Download Ollama from:

https://ollama.com/download

Start the Ollama service and download the model configured in `config.py`.

For example, if your configuration uses `llama3.2:latest`:

```bash
ollama pull llama3.2:latest
```

Make sure the model name in your Ollama installation matches `OLLAMA_MODEL` in `config.py`.

### 5. Run the Application

From the `codes` directory:

```bash
python main.py
```

The Flet application will launch with the IT Helpdesk Assistant interface.

---

## 🧪 Example Interactions

### Example 1: Laptop Information

**User:**
```text
Can you check my laptop details?
```

**Assistant:**
```text
Sure! Please provide your employee ID.
```

**User:**
```text
EMP101
```

**Assistant:**
```text
Here are your registered laptop details:

Employee: Rahul Sharma
Department: IT
Brand: Dell
Model: Latitude 5420
Serial Number: DELL-5420-001
Status: Active
```

### Example 2: Create a Support Ticket

**User:**
```text
My laptop keyboard is not working.
Please create a support ticket.
```

**Assistant:**
```text
I can help you with that.
Please provide your employee ID.
```

After collecting the required information, the AI invokes the ticket creation function and returns the generated ticket ID.

### Example 3: Check Ticket Status

**User:**
```text
Can you check ticket number 1?
```

**Assistant:**
```text
I'll check the ticket information for you.
```

The assistant retrieves the actual ticket record from SQLite and provides its current status.

*The examples illustrate the intended interaction flow. Actual responses depend on the database contents and configured AI model.*

---

## 🔧 AI Tool Calling

The core intelligence of this project comes from connecting an LLM with executable Python functions.

The AI agent has access to three backend tools:

| Function | Description |
|---|---|
| `check_laptop_details()` | Retrieves employee laptop information |
| `create_support_ticket()` | Creates and stores an IT support ticket |
| `check_ticket_status()` | Retrieves the status of an existing ticket |

The workflow:

1. The user submits a natural-language request.
2. Ollama processes the conversation.
3. The model determines whether a backend tool is required.
4. The AI agent executes the corresponding Python function.
5. The function interacts with SQLite.
6. The result is returned to the model.
7. The assistant generates a human-readable response.

This approach demonstrates practical LLM tool integration rather than relying exclusively on generated text.

---

## 🔐 Important Notes

- Ollama must be running locally.
- The configured model must be downloaded before launching the application.
- Employee and ticket information is stored in SQLite.
- The application uses sample employee records for demonstration.
- The project is currently intended as a local development and portfolio demonstration, not a production-ready enterprise helpdesk.
- Production deployment would require authentication, employee-level authorization, secure database handling, and additional operational safeguards.

---

## 🔮 Future Improvements

- [ ] Migrate the Flet interface to React.
- [ ] Replace local Ollama inference with Groq API integration.
- [ ] Develop a FastAPI backend.
- [ ] Add employee authentication and authorization.
- [ ] Introduce an advanced ticket management dashboard.
- [ ] Add ticket filtering and search.
- [ ] Implement ticket assignment to IT personnel.
- [ ] Add ticket resolution and closure workflows.
- [ ] Support conversation history persistence.
- [ ] Add analytics and support performance metrics.

---

## 👨‍💻 Developer

**Rudranil Das**

BCA Graduate | Python Developer | Full Stack Developer

<p>
  <a href="https://github.com/Rudranil2004-Das">GitHub</a> •
  <a href="https://www.linkedin.com/in/rudranil-das-34783725b">LinkedIn</a> •
  <a href="https://portfolio-jhlp.vercel.app/">Portfolio</a>
</p>

---

<p align="center">
  <strong>Built to explore the practical integration of AI, Python automation, function calling, and database-driven applications.</strong>
</p>
