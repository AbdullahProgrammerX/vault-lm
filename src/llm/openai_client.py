from src.providers.registry import get_llm

DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful documentation assistant. "
    "Answer clearly and concisely in the same language as the user."
)


def chat(message: str, system_prompt: str | None = None) -> tuple[str, str]:
    messages: list[dict[str, str]] = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    else:
        messages.append({"role": "system", "content": DEFAULT_SYSTEM_PROMPT})
    messages.append({"role": "user", "content": message})
    return chat_messages(messages)


def chat_messages(messages: list[dict[str, str]]) -> tuple[str, str]:
    return get_llm().chat_messages(messages)
