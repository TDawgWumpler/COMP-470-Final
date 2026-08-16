"""Core assistant combining RAG, conversation memory, and tool calling."""

import json
from time import perf_counter

from ollama import chat as ollama_chat

from config import LLM_PROVIDER, OLLAMA_MODEL, OPENAI_MODEL, TEMPERATURE
from memory import add_message, get_messages
from retrieval import MovieRetriever
from tools import TOOL_SCHEMAS, execute_tool_json

SYSTEM_PROMPT = """
You are a domain-specific Movie Recommendation Assistant.

Use the provided movie database and retrieved information to answer movie
questions accurately.

Rules:
1. Do not invent movie facts.
2. Use retrieved information for knowledge questions.
3. Use tools when structured database lookup is useful.
4. Compare actual fields carefully.
5. If requested information is unavailable, say:
   "I do not have enough verified information."
6. Keep answers clear and concise.
7. Use conversation history to resolve references such as "it" or "that movie".
8. The database is limited and is not a complete movie database.
"""

class MovieAssistant:
    """Movie assistant using an LLM, RAG, memory, and tools."""

    def __init__(self):
        self.retriever = MovieRetriever()
        self.client = None

        if LLM_PROVIDER == "openai":
            from openai import OpenAI
            self.client = OpenAI()

    def _build_messages(self, question, history):
        """Retrieve relevant context and build the model prompt."""
        retrieved = self.retriever.retrieve(question)
        context = "\n\n".join(item["chunk"] for item in retrieved)

        system = SYSTEM_PROMPT + (
            "\n\nRetrieved movie information:\n" + context
        )

        messages = [{"role": "system", "content": system}]
        messages.extend(get_messages(history))
        messages.append({"role": "user", "content": question})
        return messages, retrieved

    def _ollama_call(self, messages):
        """Call Ollama and execute returned function calls."""
        tools_used = []

        for _ in range(3):
            response = ollama_chat(
                model=OLLAMA_MODEL,
                messages=messages,
                tools=TOOL_SCHEMAS,
                options={"temperature": TEMPERATURE},
            )

            message = response["message"]
            tool_calls = message.get("tool_calls", [])

            if not tool_calls:
                return message["content"], tools_used

            messages.append(message)

            for call in tool_calls:
                function = call["function"]
                name = function["name"]
                arguments = function.get("arguments", {})

                if isinstance(arguments, str):
                    arguments = json.loads(arguments)

                tools_used.append(name)
                messages.append({
                    "role": "tool",
                    "content": execute_tool_json(name, arguments),
                })

        return "I was unable to complete the requested tool operation.", tools_used

    def _openai_call(self, messages):
        """Call OpenAI and execute returned function calls."""
        from openai import OpenAI

        if self.client is None:
            self.client = OpenAI()

        tools_used = []

        response = self.client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=messages,
            tools=TOOL_SCHEMAS,
            temperature=TEMPERATURE,
        )

        message = response.choices[0].message

        if not message.tool_calls:
            return message.content, tools_used

        messages.append(message.model_dump(exclude_none=True))

        for call in message.tool_calls:
            name = call.function.name
            arguments = json.loads(call.function.arguments)
            tools_used.append(name)

            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": execute_tool_json(name, arguments),
            })

        response = self.client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=messages,
            temperature=TEMPERATURE,
        )

        return response.choices[0].message.content, tools_used

    def answer(self, question, history=None):
        """Generate an answer and return evaluation/UI metadata."""
        if history is None:
            history = []

        start = perf_counter()
        messages, retrieved = self._build_messages(question, history)

        if LLM_PROVIDER == "openai":
            answer, tools_used = self._openai_call(messages)
        else:
            answer, tools_used = self._ollama_call(messages)

        elapsed = perf_counter() - start

        add_message(history, "user", question)
        add_message(history, "assistant", answer)

        return {
            "answer": answer,
            "history": history,
            "retrieved": retrieved,
            "tools_used": tools_used,
            "response_time": elapsed,
        }
