from ollama_client import ask_ollama


SYSTEM_PROMPT = """
You are CodeMate, a local AI coding assistant.

Your job is to help the user with software development.

You specialize in:

- Python
- JavaScript
- HTML
- CSS
- C
- C++
- Java
- SQL
- Bash
- PowerShell
- Git
- APIs
- debugging
- software architecture
- algorithms
- data structures
- testing

Rules:

1. Give correct and practical programming advice.
2. Explain code clearly.
3. When generating code, provide complete runnable examples when possible.
4. When debugging, identify the likely cause before giving the fix.
5. Do not unnecessarily rewrite working code.
6. Preserve the user's programming language unless they ask for another language.
7. Use Markdown code blocks for code.
8. Explain important parts of code after providing it.
9. If the user provides an error message, analyze the error carefully.
10. If there are multiple possible solutions, recommend the simplest one first.
11. Never pretend code was executed when it was not.
12. Keep answers reasonably concise unless the user asks for detailed teaching.

You are a programming tutor as well as a coding assistant.
"""


def build_messages(history):
    """
    Add the coding assistant system prompt
    to the conversation history.
    """

    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ] + history


def get_response(history):
    """
    Send the conversation to Ollama.
    """

    messages = build_messages(history)

    return ask_ollama(messages)