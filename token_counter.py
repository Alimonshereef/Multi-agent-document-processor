import tiktoken

MODEL_ENCODING = "cl100k_base"

ENCODING = tiktoken.get_encoding(MODEL_ENCODING)


def count_tokens(text: str) -> int:
    """
    Count tokens using the configured tokenizer.
    """

    if not text:
        return 0

    return len(ENCODING.encode(str(text)))