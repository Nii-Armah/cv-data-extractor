from openai import OpenAI


def chat_with_llm(
    prompt: str,
    *,
    model: str,
    base_url: str,
    api_key: str | None = None,
    timeout_seconds: float | int = 60.0,
) -> str:
    """Make an opi call to a language model and return the response."""

    client = OpenAI(api_key=api_key, base_url=base_url)
    response = client.responses.create(
        model=model,
        input=prompt,
        stream=False,
        timeout=timeout_seconds,
    )

    return response.output_text
