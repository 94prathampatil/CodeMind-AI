from core.tokenizer import Tokenizer


class TokenCounter:

    def __init__(self, tokenizer=None):
        self.tokenizer = tokenizer or Tokenizer()

    def count_tokens(self, text):
        tokens = self.tokenizer.encode(text)
        return len(tokens)

    def count_file_tokens(self, file_path):

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        return self.count_tokens(content)

    def analyze_text(self, text):

        return {
            "characters": len(text),
            "words": len(text.split()),
            "tokens": self.count_tokens(text)
        }