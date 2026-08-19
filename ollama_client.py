from ollama import chat


MODEL = "llama3.2:3b"


def ask_ollama(messages):
    """
    Send conversation messages to the local Ollama model.
    """

    response = chat(
        model=MODEL,
        messages=messages
    )

    return response.message.content