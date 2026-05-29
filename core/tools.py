import json
from typing import Optional, Literal, List
from mcp.types import CallToolResult, TextContent
from mcp_client import MCPClient


class ToolManager:
    @classmethod
    async def get_all_tools(cls, clients: dict[str, MCPClient]) -> list:
        """Return all tools from every client in Mistral function-calling format."""
        tools = []
        for client in clients.values():
            tool_models = await client.list_tools()
            tools += [
                {
                    "type": "function",
                    "function": {
                        "name": t.name,
                        "description": t.description or "",
                        "parameters": t.inputSchema,
                    },
                }
                for t in tool_models
            ]
        return tools

    @classmethod
    async def _find_client_with_tool(
        cls, clients: list[MCPClient], tool_name: str
    ) -> Optional[MCPClient]:
        """Find the first client that exposes the named tool."""
        for client in clients:
            tools = await client.list_tools()
            if any(t.name == tool_name for t in tools):
                return client
        return None

    @classmethod
    def _build_tool_result_message(
        cls,
        tool_call_id: str,
        content: str,
        status: Literal["success", "error"],
    ) -> dict:
        """Build a Mistral tool-result message dict."""
        text = f"[ERROR] {content}" if status == "error" else content
        return {
            "role": "tool",
            "tool_call_id": tool_call_id,
            "content": text,
        }

    @classmethod
    async def execute_tool_requests(
        cls, clients: dict[str, MCPClient], response
    ) -> List[dict]:
        """Execute every tool_call in a Mistral response and return result messages."""
        tool_calls = response.choices[0].message.tool_calls or []
        result_messages: list[dict] = []

        for tool_call in tool_calls:
            tool_call_id = tool_call.id
            tool_name = tool_call.function.name

            try:
                tool_input = json.loads(tool_call.function.arguments)
            except (json.JSONDecodeError, TypeError):
                tool_input = {}

            client = await cls._find_client_with_tool(
                list(clients.values()), tool_name
            )

            if not client:
                result_messages.append(
                    cls._build_tool_result_message(
                        tool_call_id, "Could not find that tool", "error"
                    )
                )
                continue

            try:
                tool_output: CallToolResult | None = await client.call_tool(
                    tool_name, tool_input
                )
                items = tool_output.content if tool_output else []
                content_list = [
                    item.text for item in items if isinstance(item, TextContent)
                ]
                result_messages.append(
                    cls._build_tool_result_message(
                        tool_call_id,
                        json.dumps(content_list),
                        "error" if tool_output and tool_output.isError else "success",
                    )
                )
            except Exception as e:
                error_message = f"Error executing tool '{tool_name}': {e}"
                print(error_message)
                result_messages.append(
                    cls._build_tool_result_message(
                        tool_call_id,
                        json.dumps({"error": error_message}),
                        "error",
                    )
                )

        return result_messages
