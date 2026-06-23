import re
from dataclasses import dataclass


@dataclass
class KnowledgeItem:
    title: str
    origin: str
    content: str
    score: int
    source_type: str


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def tokenize(text: str) -> set[str]:
    words = re.findall(r"[a-zA-ZÀ-ÿ0-9]{3,}", text.lower())
    return set(words)


def score_text(query: str, content: str) -> int:
    query_tokens = tokenize(query)
    content_tokens = tokenize(content)

    if not query_tokens or not content_tokens:
        return 0

    matches = query_tokens.intersection(content_tokens)
    return len(matches)


def summarize_text(content: str, query: str, max_chars: int = 1600) -> str:
    content = clean_text(content)

    if len(content) <= max_chars:
        return content

    query_tokens = tokenize(query)
    sentences = re.split(r"(?<=[.!?])\s+", content)

    ranked_sentences = []

    for sentence in sentences:
        score = len(tokenize(sentence).intersection(query_tokens))
        if score > 0:
            ranked_sentences.append((score, sentence))

    ranked_sentences.sort(key=lambda item: item[0], reverse=True)

    selected = " ".join(sentence for _, sentence in ranked_sentences[:8])
    selected = clean_text(selected)

    if selected:
        return selected[:max_chars]

    return content[:max_chars]
