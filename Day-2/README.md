# Day 2 – AI Agents, Tool Calling, Agent Loop & MCP

## 1. Project Overview

Day 2 focuses on understanding how an LLM can move beyond generating text and interact with external tools to perform specific tasks.

An LLM by itself generates responses based on its input and learned patterns. To perform external operations, an application can provide tools that the model can request.

In this project, I implemented:
- Python-based tools.
- Gemini Function Calling.
- A basic AI Agent Loop from scratch.
- Maximum step control to prevent infinite execution.
- MCP Client integration with a filesystem MCP server.
- Tool description testing.

## 2. Learning Objectives

By completing Day 2, the following concepts were covered:

- Limitations of standalone LLMs.
- Tools and Function Calling.
- Tool descriptions and parameters.
- AI Agent fundamentals.
- Agent Loop architecture.
- Maximum step count and stop conditions.
- Model Context Protocol (MCP).
- MCP Host, Client, and Server.
- MCP communication using STDIO.
- Calling MCP tools from Python.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application and agent development |
| Google Gemini API | LLM and function calling |
| Google GenAI SDK | Gemini integration |
| MCP SDK | MCP client implementation |
| Node.js and npm | Running the filesystem MCP server |
| Filesystem MCP Server | Exposing filesystem tools |
| Asyncio | Asynchronous MCP communication |
| Git and GitHub | Version control |

## 4. Understanding LLM Limitations

### What can an LLM do?

An LLM can:
- Answer questions.
- Generate text.
- Summarize information.
- Explain technical concepts.
- Understand user instructions.

### What cannot a standalone LLM do?

A standalone LLM cannot directly perform arbitrary external operations such as:
- Checking live order status from a private database.
- Reading local files.
- Sending an email through an external email service.
- Executing a user-defined Python function.

For these operations, the application needs to provide an appropriate integration or tool.

### How do tools solve this limitation?

Tools allow an LLM application to connect model decisions with external functions.

The model identifies a suitable tool and returns a structured request. The application executes the function and sends its result back to the model.

## 5. What is Function Calling?

Function Calling allows an LLM to request that an application execute a predefined function.

Important: The model does not directly execute the Python function. The application is responsible for executing it.

### Function Calling Workflow

```text
          User Request
               |
               v
           LLM Model
               |
               v
       Function Selection
               |
               v
       Structured Arguments
               |
               v
      Python Application
               |
               v
        Execute Function
               |
               v
         Tool Result
               |
               v
          LLM Model
               |
               v
          Final Answer
```

### Example

User:

```text
What is 250 multiplied by 4?
```

The model may request:

```json
{
  "name": "calculator",
  "arguments": {
    "a": 250,
    "b": 4,
    "operation": "multiply"
  }
}
```

The Python application executes the calculator function.

Result:

```text
1000
```

The result is then provided back to the model so it can generate the final response.

## 6. What Makes a Good Tool?

A good tool should have:

1. Clear name: The function name should describe its purpose.
2. Precise description: Explain when and why the tool should be used.
3. Simple parameters: Avoid unnecessary or confusing inputs.
4. Helpful errors: Return understandable error messages.

### Example of a Poor Tool Description

```text
Check something.
```

### Example of a Better Tool Description

```text
Use this tool when the user asks about an order's
delivery or processing status. Pass the exact order
ID as an integer. Returns the status of that order.
```

A clear description helps the model select and use the correct tool more reliably.

## 7. What is an AI Agent?

An AI Agent is an application that uses an AI model to decide what action to take, uses available tools when needed, observes their results, and continues until it reaches a stopping condition.

An agent combines:
- LLM reasoning.
- Tool selection.
- Tool execution.
- Result processing.
- Stop conditions.

### Agent Loop

```text
       User Request
            |
            v
       LLM Thinks
            |
            v
      Select a Tool
            |
            v
      Execute Tool
            |
            v
       Read Result
            |
            v
     Think Again
            |
            v
   More Action Needed?
        /       \
      Yes        No
       |          |
       v          v
   Repeat     Final Answer
```

### Agent Loop Explanation

1. The user submits a request.
2. The application sends the request to the LLM.
3. The model decides whether a tool is required.
4. If a tool is requested, the application executes it.
5. The result is sent back to the model.
6. The model may request another tool or generate a final answer.
7. The application stops when the final answer is generated or the maximum step limit is reached.

## 8. What Makes a Good Agent?

A reliable agent should have:

### 8.1 Narrow and Clear Responsibility

An agent should have a clearly defined purpose rather than trying to perform every possible task.

### 8.2 Small Set of Well-Described Tools

Providing only the necessary tools makes tool selection easier and reduces unnecessary complexity.

### 8.3 Stop Condition

The agent must know when to stop and return its final answer.

### 8.4 Maximum Step Count

A maximum step count prevents an agent from continuing indefinitely.

In this implementation:

```python
MAX_STEPS = 5
```

The agent stops when it reaches the configured maximum number of iterations.

### 8.5 Human Confirmation

Irreversible or sensitive actions, such as payments and deletions, should require human confirmation before execution.

### 8.6 Logging

Logging agent steps, selected tools, arguments, and results helps with debugging and troubleshooting.

## 9. Practical Implementation

### 9.1 Creating Python Tools

File: `day2_tools.py`

Two Python functions were implemented.

**Tool 1: Calculator**

Supports:
- Addition
- Subtraction
- Multiplication
- Division

Example:

```python
def calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero"
        return a / b
    else:
        return "Error: Invalid operation"
```

**Tool 2: Fake Order Status**

This function returns the status of sample orders.

Example:

```python
def get_order_status(order_id):
    orders = {
        101: "Shipped",
        102: "Processing",
        103: "Delivered"
    }

    if order_id not in orders:
        return f"Error: Order {order_id} not found"

    return orders[order_id]
```

Sample execution:

| Function | Input | Result |
|---|---|---|
| Calculator | 10 + 5 | 15 |
| Order Status | Order 101 | Shipped |
| Order Status | Order 102 | Processing |
| Order Status | Order 103 | Delivered |

Note: Order status is simulated using sample data, not retrieved from a real order management system.

### 9.2 Building the Agent Loop

File: `agent_loop.py`

Purpose:

Build a basic AI Agent using Python and Gemini Function Calling without relying on an agent framework.

Key implementation components:

| Component | Responsibility |
|---|---|
| Gemini Client | Communicates with the model |
| Function Declarations | Describes available tools |
| Available Tools | Maps tool names to Python functions |
| User Query | Provides the agent's task |
| History | Maintains conversation and tool results |
| MAX_STEPS | Limits agent iterations |
| Tool Execution | Executes requested Python functions |
| Final Response | Returns the model's answer |

### Important Implementation Logic

```python
MAX_STEPS = 5

for step in range(MAX_STEPS):
    response = client.models.generate_content(
        model=MODEL,
        contents=history,
        config=types.GenerateContentConfig(tools=[tool])
    )

    if not response.function_calls:
        print(response.text)
        return
```

The loop checks whether the model requested a function call. If no function is requested, it returns the final response.

If the maximum number of steps is reached, the agent stops.

### Agent Test Results

| User Request | Selected Tool | Result |
|---|---|---|
| Check order 101 | get_order_status | Shipped |
| Multiply 250 by 4 | calculator | 1000 |
| Check order 102 | get_order_status | Processing |

### 9.3 Tool Description Experiment

The order-status tool description was temporarily changed to:

```text
Check something.
```

The model still selected the correct tool for the test request.

After the experiment, the precise description was restored.

Learning:
A vague description does not guarantee that a model will fail. However, precise descriptions improve clarity and make tool selection more reliable.

## 10. Understanding MCP (Model Context Protocol)

### What is MCP?

MCP stands for Model Context Protocol.

It is an open protocol that standardizes how AI applications connect to external tools and data sources.

A simple analogy:

MCP works like a USB standard for AI applications. A compatible application can connect to different MCP servers using a common protocol.

### Why is MCP useful?

Without a standard protocol, different applications may require separate custom integrations for external tools.

MCP provides a common approach for exposing and consuming tools and other capabilities.

## 11. MCP Architecture

MCP has three important components:

### 11.1 MCP Host

The Host is the AI application that coordinates interactions with MCP servers.

Examples include compatible AI applications and IDEs.

### 11.2 MCP Client

The Client manages the connection between the Host application and an MCP Server.

A Host can create a separate client connection for each server.

### 11.3 MCP Server

The Server exposes capabilities such as:
- Tools
- Resources
- Prompts

The server makes these capabilities available to compatible clients.

### MCP Architecture Diagram

```text
          MCP Host
       (AI Application)
              |
              v
          MCP Client
              |
              v
          MCP Server
              |
              v
       External Capability
        (Tools / Data)
```

### Difference Between Host, Client, and Server

| Component | Responsibility |
|---|---|
| Host | Main AI application |
| Client | Manages the server connection |
| Server | Exposes tools and other capabilities |

## 12. MCP Communication Methods

### STDIO

STDIO stands for Standard Input/Output.

It is commonly used when the MCP client launches a local MCP server as a subprocess.

Communication takes place through standard input and output streams.

### Streamable HTTP

Streamable HTTP is a transport method used for communication with remote MCP servers over HTTP.

### Difference

| STDIO | Streamable HTTP |
|---|---|
| Commonly used for local processes | Used for remote server communication |
| Uses standard input/output | Uses HTTP |
| Client typically launches the server process | Client connects to an HTTP endpoint |

## 13. Practical MCP Filesystem Integration

File: `mcp_client.py`

Purpose:

Connect a Python application to a local filesystem MCP server and discover and call its available tools.

### Environment Setup

The following components were installed and configured:

- Python MCP SDK.
- Node.js.
- npm.
- Filesystem MCP server package.

### Starting the Filesystem MCP Server

The server was tested using:

```bash
npx -y @modelcontextprotocol/server-filesystem --read-only .
```

The server was configured in read-only mode.

### Connecting Through Python

The Python MCP client launches the filesystem server through STDIO.

The client establishes a connection and retrieves the available tools.

### Listing Available Tools

The implementation uses:

```python
tools = await client.list_tools()

for tool in tools.tools:
    print(tool.name, tool.description)
```

### Calling an MCP Tool

The implementation calls the `list_directory` tool:

```python
result = await client.call_tool(
    "list_directory",
    {"path": "."}
)
```

The server returns directory information to the Python application.

### Successful Execution

The MCP client successfully connected to the filesystem server.

The discovered tools included:

- read_file
- read_text_file
- read_media_file
- read_multiple_files
- list_directory
- list_directory_with_sizes
- directory_tree
- search_files
- get_file_info
- list_allowed_directories

The `list_directory` tool was successfully executed and returned the contents of the allowed Day-2 directory.

### MCP Integration Workflow

```text
        Python Application
             (Host)
               |
               v
          MCP Client
               |
          STDIO Connection
               |
               v
      Filesystem MCP Server
               |
               v
        list_directory
               |
               v
       Directory Contents
               |
               v
       Python Application
```

Important implementation distinction:

The Gemini-based AI Agent and the filesystem MCP Client were implemented as separate practical exercises. The Gemini agent was not connected to the filesystem MCP server in this project.

## 14. Security Considerations

The filesystem MCP server was started using read-only mode.

```bash
npx -y @modelcontextprotocol/server-filesystem --read-only .
```

Benefits:
- Prevents filesystem modification through the exposed server tools.
- Restricts the server to its configured allowed directory.
- Reduces the risk of accidental changes during testing.

For production agents, sensitive or irreversible actions should also have appropriate authorization and human approval.

## 15. Important Interview Questions and Answers

### Q1. What is an AI Agent?

An AI Agent is an application that uses an AI model to decide actions, invoke tools, process results, and continue until it reaches a defined stopping condition.

### Q2. What is Function Calling?

Function Calling allows an LLM to request execution of a predefined function by returning structured arguments to the application.

### Q3. Does the LLM execute the Python function directly?

No. The model generates a structured tool request. The application receives the request, executes the actual Python function, and sends the result back to the model.

### Q4. What is the difference between an LLM and an AI Agent?

An LLM generates responses based on input. An AI Agent uses an LLM together with tools, execution logic, and a control loop to perform tasks.

### Q5. What is an Agent Loop?

An Agent Loop is the repeated process of sending input to the model, selecting and executing tools, reading results, and continuing until a stop condition is reached.

### Q6. Why do we need MAX_STEPS?

MAX_STEPS limits the number of agent iterations. It prevents an agent from running indefinitely.

### Q7. What happens if a tool continuously returns errors?

The application should handle errors, provide useful feedback to the model, and enforce maximum step limits and clear stopping conditions.

### Q8. What makes a good tool description?

A good description includes a clear purpose, when to use the tool, required parameters, and expected output.

### Q9. What is MCP?

MCP is Model Context Protocol, an open protocol that standardizes how AI applications connect to external tools and data sources.

### Q10. What are the three main components of MCP?

Host, Client, and Server.

### Q11. What is an MCP Host?

The Host is the main AI application that manages and coordinates MCP interactions.

### Q12. What is an MCP Client?

The Client manages the connection and communication between an MCP Host and an MCP Server.

### Q13. What is an MCP Server?

An MCP Server exposes tools, resources, and prompts to compatible AI applications.

### Q14. What is the difference between MCP Host, Client, and Server?

The Host is the AI application, the Client manages the connection, and the Server provides the available capabilities.

### Q15. What is STDIO in MCP?

STDIO is a transport method that allows an MCP client and a local server process to communicate through standard input and output streams.

### Q16. What is Streamable HTTP in MCP?

Streamable HTTP is a transport method that allows MCP clients to communicate with remote servers over HTTP.

### Q17. Why is MCP useful?

MCP provides a standardized integration approach, allowing compatible AI applications to connect to different external tool servers.

### Q18. What is the difference between a tool and an MCP Server?

A tool is an individual callable capability. An MCP Server is a service that can expose multiple tools and other capabilities.

### Q19. Why should sensitive agent actions require human confirmation?

Human confirmation provides an additional safety check before irreversible or sensitive operations such as payments or deletions.

### Q20. Why is logging important in AI Agents?

Logging helps developers understand the agent's decisions, tool calls, execution results, and failures during troubleshooting.

## 16. Challenges and Learnings

| Challenge / Learning | Resolution or Understanding |
|---|---|
| Tool selection | Used function declarations and descriptions |
| Vague tool description | Compared vague and precise descriptions |
| Infinite agent execution | Added maximum step control |
| Tool execution | Implemented Python function execution |
| Gemini SDK response handling | Used the supported response structure |
| MCP connection | Connected Python client to filesystem server |
| MCP tool discovery | Retrieved available server tools |
| MCP tool execution | Successfully called `list_directory` |
| Filesystem security | Started the server in read-only mode |

## 17. How to Run the Project

Activate the virtual environment from the project root:

```bash
source .venv/bin/activate
```

Configure the Gemini API key if it is not already available:

```bash
export GEMINI_API_KEY="your_api_key"
```

Navigate to Day-2:

```bash
cd Day-2
```

Run the Python tools:

```bash
python day2_tools.py
```

Run the Gemini AI Agent:

```bash
python agent_loop.py
```

Run the MCP Client:

```bash
python mcp_client.py
```

Ensure Node.js and npm are installed before running the filesystem MCP client.

## 18. Key Takeaways

After completing Day 2, I gained practical understanding of:

- LLM limitations and external tool integration.
- Function Calling using Gemini.
- Python tool implementation.
- AI Agent architecture.
- Agent Loop implementation from scratch.
- Tool descriptions and parameter definitions.
- Maximum step control and stop conditions.
- MCP architecture and components.
- STDIO communication.
- Filesystem MCP server integration.
- MCP tool discovery and execution.
- Read-only filesystem access.

## 19. Completion Status

**Day 2 – Completed**

The exercises demonstrated how Python applications can use LLMs, execute external functions, manage agent workflows, and connect to MCP servers through a standardized protocol.