def split_text(text: str, words_per_chunk: int = 65):
    words = text.split()
    return [" ".join(words[start:start + words_per_chunk]) for start in range(0, len(words), words_per_chunk)]
