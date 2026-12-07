import tiktoken


class Tokenizer:

    def __init__(self, encoding_name="cl100k_base"):
        self.encoding_name = encoding_name
        self.encoding = tiktoken.get_encoding(encoding_name)

    def encode(self, text):
        return self.encoding.encode_ordinary(text)

    def decode(self, tokens):
        return self.encoding.decode(tokens)

    def get_token_details(self, text):

        tokens = self.encode(text)

        details = []

        for token in tokens:
            token_bytes = self.encoding.decode_single_token_bytes(token)

            details.append({
                "token_id": token,
                "text": token_bytes.decode(
                    "utf-8", errors="backslashreplace"
                )
            })

        return details