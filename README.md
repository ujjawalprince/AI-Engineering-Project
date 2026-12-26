# AI Engineering – 5-Day Hands-on Learning Project

<p align="center">
  <strong>From LLM Fundamentals to AI Agents and MCP Integration</strong>
</p>

## Project Overview

This repository documents a practical, hands-on learning journey based on the **AI Engineering – 5-Day Self-Study Guide**.

The project focuses on understanding Large Language Models (LLMs), building Python-based AI applications, implementing prompt engineering, developing AI agents, integrating external tools, and working with Model Context Protocol (MCP).

The objective is to understand how AI applications work internally and implement the concepts through practical exercises using Python and the Google Gemini API.

## Learning Objectives

- Understand Large Language Models and Generative AI.
- Integrate LLMs into Python applications.
- Work with Gemini API and token usage.
- Implement prompt engineering techniques.
- Generate and validate structured LLM outputs.
- Build reusable LLM clients.
- Understand AI Agents and Function Calling.
- Implement an Agent Loop from scratch.
- Integrate external tools using Python.
- Understand MCP architecture and communication.
- Complete a practical AI Engineering capstone project.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.12 |
| LLM Provider | Google Gemini |
| AI Integration | Google GenAI SDK |
| Data Validation | Pydantic |
| HTTP Communication | HTTPX |
| Asynchronous Programming | Asyncio |
| Agent Development | Gemini Function Calling |
| Tool Integration | Python Functions |
| AI Protocol | Model Context Protocol (MCP) |
| MCP Server | Filesystem MCP Server |
| MCP Transport | STDIO |
| Runtime | Node.js and npm |
| Version Control | Git |
| Repository Hosting | GitHub |

## Repository Structure

```text
AI-Engineering-Project/
│
├── Day-1/
│   ├── README.md
│   ├── gemini_test.py
│   ├── llm_client.py
│   ├── prerequisite_test.py
│   ├── prompt_comparison.py
│   ├── test_llm_client.py
│   └── ticket_classifier.py
│
├── Day-2/
│   ├── README.md
│   ├── agent_loop.py
│   ├── day2_tools.py
│   └── mcp_client.py
│
├── .gitignore
└── README.md
```

## Learning Roadmap and Progress

| Day | Learning Area | Status |
|---|---|---|
| Day 1 | LLM Fundamentals, Gemini API, Prompt Engineering, Structured Output | Completed |
| Day 2 | Function Calling, AI Agents, Agent Loop, MCP Integration | Completed |
| Day 3 | Next learning module from the study guide | Pending |
| Day 4 | Next learning module from the study guide | Pending |
| Day 5 | Capstone Project and final implementation | Pending |

## Day-wise Documentation

### Day 1 – LLM Fundamentals and Prompt Engineering

**Objective:** Understand LLM fundamentals and build Python applications using the Gemini API.

Topics covered:
- LLM fundamentals.
- Gemini API integration.
- Input and output token usage.
- Token-based cost estimation.
- Reusable LLM client.
- Retry and timeout handling.
- Prompt Engineering.
- Structured output using Pydantic.
- Ticket classification and consistency testing.

Implementation files:
- `gemini_test.py`
- `llm_client.py`
- `test_llm_client.py`
- `prerequisite_test.py`
- `prompt_comparison.py`
- `ticket_classifier.py`

**Detailed documentation:** [Day 1 – Complete Guide](Day-1/README.md)

### Day 2 – AI Agents, Tool Calling and MCP

**Objective:** Understand how LLM applications interact with external tools and implement a basic AI Agent and MCP Client.

Topics covered:
- LLM limitations.
- Function Calling.
- Tool descriptions and parameters.
- AI Agent fundamentals.
- Agent Loop implementation.
- Maximum step count and stop conditions.
- MCP architecture.
- MCP Host, Client and Server.
- STDIO communication.
- Filesystem MCP Server integration.
- MCP tool discovery and execution.

Implementation files:
- `day2_tools.py`
- `agent_loop.py`
- `mcp_client.py`

**Detailed documentation:** [Day 2 – Complete Guide](Day-2/README.md)

## Overall Architecture

The project progresses through two practical areas:

### 1. LLM Application Workflow

```text
User Input
    |
    v
Python Application
    |
    v
Prompt Engineering
    |
    v
Gemini API
    |
    v
LLM Response
    |
    v
Response Processing
    |
    v
Pydantic Validation
    |
    v
Structured Output
```

### 2. AI Agent and Tool Calling Workflow

```text
User Request
     |
     v
  Gemini LLM
     |
     v
  Tool Selection
     |
     v
Python Application
     |
     v
  Tool Execution
     |
     v
  Tool Result
     |
     v
  Gemini LLM
     |
     v
 Final Response
```

### 3. MCP Integration Workflow

```text
Python Application (Host)
          |
          v
      MCP Client
          |
          v
    STDIO Connection
          |
          v
Filesystem MCP Server
          |
          v
     MCP Tools
          |
          v
    Tool Results
```

**Implementation note:** The Gemini AI Agent and filesystem MCP Client are separate practical exercises at this stage. They have not yet been combined into one integrated application.

## Key Practical Achievements

### Day 1
- Successfully connected Python to the Gemini API.
- Retrieved input and output token usage.
- Implemented token-based cost estimation.
- Developed a reusable LLM client.
- Implemented retry and timeout handling.
- Compared different prompt styles.
- Built a ticket classifier using structured output.
- Tested the expected schema across 20 executions.

### Day 2
- Created calculator and order-status Python tools.
- Implemented Gemini Function Calling.
- Built a basic Agent Loop without an agent framework.
- Added maximum step control.
- Tested tool description quality.
- Connected a Python MCP Client to a filesystem MCP Server.
- Discovered and successfully executed MCP filesystem tools.
- Used read-only mode for filesystem access.

## Environment Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Git
- Google Gemini API key
- VS Code or another Python development environment
- WSL Ubuntu (used for this project)

### Step 1: Clone the Repository

```bash
git clone https://github.com/ujjawalprince/AI-Engineering-Project.git

cd AI-Engineering-Project
```

### Step 2: Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install google-genai pydantic httpx "mcp[cli]"
```

### Step 4: Configure Gemini API Key

```bash
export GEMINI_API_KEY="your_api_key"
```

Do not commit API keys, passwords, or other secrets to GitHub.

### Step 5: Run the Exercises

Day 1:

```bash
cd Day-1
python gemini_test.py
```

Day 2:

```bash
cd Day-2
python agent_loop.py
python mcp_client.py
```

## Engineering Practices Followed

- Modular Python code organization.
- Environment variables for API credentials.
- Reusable application components.
- Structured response validation.
- Error handling and retry logic.
- Maximum execution limits for agents.
- Read-only filesystem MCP access.
- Git-based version control.
- Day-wise technical documentation.

## Future Learning and Capstone

The remaining days will follow the original self-study guide.

The final objective is to complete the capstone project by applying the concepts learned throughout the five-day program.

## Repository

GitHub: [AI Engineering Project](https://github.com/ujjawalprince/AI-Engineering-Project)

## Author

**AI Engineering – Practical Learning and Implementation**

This repository represents hands-on learning, experimentation, implementation, and technical documentation of AI Engineering concepts.

## Project Status

**Day 1: Completed**

**Day 2: Completed**

**Day 3–5: In Progress / Planned**

