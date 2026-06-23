import os
from pathlib import Path

import requests
from bs4 import BeautifulSoup

from utils.text_utils import KnowledgeItem, clean_text, score_text, summarize_text


class WebService:
    def __init__(self):
        sources_file = os.getenv("SOURCES_FILE", "config/sources.txt")
        self.sources_path = Path(sources_file)

    def search(self, query: str) -> list[KnowledgeItem]:
        urls = self._load_urls()
        results = []

        for url in urls:
            content = self._fetch_page_text(url)
            if not content:
                continue

            score = score_text(query, content)
            if score <= 0:
                continue

            results.append(
                KnowledgeItem(
                    title=url,
                    origin=url,
                    content=summarize_text(content, query),
                    score=score,
                    source_type="web",
                )
            )

        return sorted(results, key=lambda item: item.score, reverse=True)

    def _load_urls(self) -> list[str]:
        if not self.sources_path.exists():
            return []

        urls = []

        for line in self.sources_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            urls.append(line)

        return urls

    def _fetch_page_text(self, url: str) -> str:
        try:
            response = requests.get(
                url,
                timeout=15,
                headers={"User-Agent": "Mozilla/5.0"},
            )
            response.raise_for_status()
        except requests.RequestException:
            return ""

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "noscript", "svg"]):
            tag.decompose()

        text = soup.get_text(separator=" ")
        return clean_text(text)
