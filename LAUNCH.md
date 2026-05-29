# How to Launch the Project

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) installed
- A Mistral API key

## Setup

1. Install dependencies:
   ```
   uv sync
   ```

2. Create a `.env` file at the project root:
   ```
   MISTRAL_MODEL=mistral-large-latest
   MISTRAL_API_KEY=your_api_key_here
   USE_UV=1
   ```

---

## Running the CLI App

```
uv run main.py
```

This starts the interactive chat CLI powered by Mistral. You can:
- Type a message to chat with the model
- Type `@filename` to reference a document (e.g. `@report.pdf`)
- Type `/summarize report.pdf` to summarize a document
- Type `/rewrite_as_markdown report.pdf` to rewrite a document in Markdown

---

## Running the MCP Server

The MCP server exposes tools, resources, and prompts over the MCP protocol.

### STDIO mode (default, used internally by the CLI app)

```
uv run mcp_server.py
```

### Streamable HTTP mode (used for MCP Inspector)

```
uv run mcp_server.py streamable-http
```

The server starts on `http://localhost:8000/mcp`.

---

## Inspecting the MCP Server with MCP Inspector

1. Start the server in HTTP mode:
   ```
   uv run mcp_server.py streamable-http
   ```

2. Open the MCP Inspector:
   ```
   npx @modelcontextprotocol/inspector
   ```

3. In the browser UI at `http://localhost:6274`, set:
   - **Transport**: `Streamable HTTP`
   - **URL**: `http://localhost:8000/mcp`

4. Click **Connect**.

You can now browse tools, resources, and prompts and call them interactively.
