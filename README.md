# MCP Chat

MCP Chat is a command-line interface application that enables interactive chat capabilities with AI models through the Mistral API. The application supports document retrieval, command-based prompts, and extensible tool integrations via the MCP (Model Context Protocol) architecture.

## About This Project

This project was built while following the **[Introduction to Model Context Protocol](https://anthropic.skilljar.com/introduction-to-model-context-protocol)** course by Anthropic — which I highly recommend.

What makes this course great is its approach: the boilerplate (CLI, chat loop, Mistral integration) is already implemented for you, so you can focus entirely on the MCP-specific parts and implement them from scratch. You learn how to:

- Implement your own **tools**, **resources**, and **prompts** on the server side
- Implement the **MCP client** that connects to and communicates with the server
- Use **MCP Inspector**, a browser-based GUI for testing your MCP server interactively
- Use **uv**, a fast modern Python package manager — a useful tool to know beyond MCP itself

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- A Mistral API key

## Setup

1. Create a `.env` file at the project root:

```
MISTRAL_MODEL=mistral-large-latest
MISTRAL_API_KEY=your_api_key_here
USE_UV=1
```

2. Install dependencies:

```bash
uv sync
```

## Running the App

```bash
uv run main.py
```

## Usage

### Basic chat

Type any message and press Enter to chat with the model.

### Document references

Use `@` followed by a document ID to include that document's content in your query:

```
> Tell me about @deposition.md
```

### Prompt commands

Use `/` followed by a command name and a document ID to run a server-defined prompt:

```
> /summarize deposition.md
> /rewrite_as_markdown report.pdf
```

Commands and document IDs auto-complete when you type `/` or `@`.

## MCP Server

The MCP server (`mcp_server.py`) exposes the following over the MCP protocol:

### Tools

| Name | Description |
|---|---|
| `read_doc_contents` | Read the contents of a document by ID |
| `edit_document` | Replace a string in a document's content |

### Resources

| URI | Description |
|---|---|
| `docs://documents` | List of all document IDs |
| `docs://documents/{doc_id}` | Contents of a specific document |

### Prompts

| Name | Description |
|---|---|
| `summarize` | Prompt to summarize a document |
| `rewrite_as_markdown` | Prompt to rewrite a document in Markdown format |

## Inspecting the MCP Server

1. Start the server in HTTP mode:

```bash
uv run mcp_server.py streamable-http
```

2. Open the inspector:

```bash
npx @modelcontextprotocol/inspector
```

3. In the browser UI at `http://localhost:6274`, set:
   - **Transport**: `Streamable HTTP`
   - **URL**: `http://localhost:8000/mcp`

4. Click **Connect**.

