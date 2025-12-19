from openai.types.chat import ChatCompletionSystemMessageParam, ChatCompletionUserMessageParam


def build_messages(
    prompt: str,
) -> list[ChatCompletionUserMessageParam | ChatCompletionUserMessageParam]:
    """ Build a list of message for the openAI chat API.

    Args:
     Prompt (str): The user prompt.\

     Returns:
        list[ChatCompletionSystemMessageParam | ChatCompletionUserMessageParam]: A list of messages.
    """

    return [
        ChatCompletionSystemMessageParam(role="User", content=prompt),
    ]