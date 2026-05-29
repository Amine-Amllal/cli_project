import os
from mistralai.client import Mistral


class MistralService:
    def __init__(self, model: str):
        api_key = os.getenv("MISTRAL_API_KEY", "")
        self.client = Mistral(api_key=api_key)
        self.model = model

    def add_user_message(self, messages: list, message):
        """Append a user message. Accepts a plain string."""
        messages.append({"role": "user", "content": message})

    def add_assistant_message(self, messages: list, response):
        """Append the assistant turn from a Mistral ChatCompletionResponse."""
        msg = response.choices[0].message
        assistant_message: dict = {
            "role": "assistant",
            "content": msg.content or "",
        }
        if msg.tool_calls:
            assistant_message["tool_calls"] = [
                {
                    "id": tc.id,
                    "type": "function",
                    "function": {
                        "name": tc.function.name,
                        "arguments": tc.function.arguments,
                    },
                }
                for tc in msg.tool_calls
            ]
        messages.append(assistant_message)

    def text_from_message(self, response) -> str:
        """Extract plain text from a Mistral ChatCompletionResponse."""
        content = response.choices[0].message.content
        return content if content is not None else ""

    def chat(
        self,
        messages,
        system=None,
        temperature=1.0,
        stop_sequences=[],
        tools=None,
        # kept for API compatibility — Mistral has no extended thinking
        thinking=False,
        thinking_budget=1024,
    ):
        all_messages = []
        if system:
            all_messages.append({"role": "system", "content": system})
        all_messages.extend(messages)

        params = {
            "model": self.model,
            "max_tokens": 8000,
            "messages": all_messages,
            "temperature": temperature,
        }

        if stop_sequences:
            params["stop"] = stop_sequences

        if tools:
            params["tools"] = tools

        return self.client.chat.complete(**params)
