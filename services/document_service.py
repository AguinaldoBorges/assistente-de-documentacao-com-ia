import os
from pathlib import Path

from utils.text_utils import KnowledgeItem, clean_text, score_text, summarize_text


class DocumentService:
    SUPPORTED_EXTENSIONS = {".txt", ".md", ".html"}

    def __init__(self):
        documents_dir = os.getenv("DOCUMENTS_DIR", "documentos")
        self.documents_path = Path(documents_dir)

    def search(self, query: str) -> list[KnowledgeItem]:
        if not self.documents_path.exists():
            return []

        results = []

        for file_path in self._iter_documents():
            content = self._read_file(file_path)
            if not content:
                continue

            score = score_text(query, content)
            if score <= 0:
                continue

            results.append(
                KnowledgeItem(
                    title=file_path.name,
                    origin=str(file_path),
                    content=summarize_text(content, query),
                    score=score,
                    source_type="document",
                )
            )

        return sorted(results, key=lambda item: item.score, reverse=True)

    def _iter_documents(self):
        return (
            path
            for path in self.documents_path.rglob("*")
            if path.is_file() and path.suffix.lower() in self.SUPPORTED_EXTENSIONS
        )

    def _read_file(self, file_path: Path) -> str:
        try:
            return clean_text(file_path.read_text(encoding="utf-8", errors="ignore"))
        except OSError:
            return ""
