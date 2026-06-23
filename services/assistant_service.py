import os
from dataclasses import asdict

from services.document_service import DocumentService
from services.gemini_service import GeminiService
from services.web_service import WebService


class AssistantService:
    def __init__(self):
        self.max_context_chars = int(os.getenv("MAX_CONTEXT_CHARS", "7000"))
        self.document_service = DocumentService()
        self.web_service = WebService()
        self.gemini_service = GeminiService()

    def answer(self, question: str) -> dict:
        sources = self._search_sources(question)
        context = self._build_context(sources)

        answer = self.gemini_service.generate_answer(
            question=question,
            context=context,
            has_context=bool(sources),
        )

        return {
            "answer": answer,
            "sources": [asdict(source) for source in sources],
            "used_context": bool(sources),
        }

    def _search_sources(self, question: str):
        document_results = self.document_service.search(question)
        web_results = self.web_service.search(question)

        results = document_results + web_results
        results.sort(key=lambda item: item.score, reverse=True)

        return results[:5]

    def _build_context(self, sources) -> str:
        if not sources:
            return ""

        context_blocks = []

        for index, source in enumerate(sources, start=1):
            block = (
                f"Fonte {index}: {source.title}\n"
                f"Origem: {source.origin}\n"
                f"Conteúdo:\n{source.content}\n"
            )
            context_blocks.append(block)

        context = "\n---\n".join(context_blocks)
        return context[: self.max_context_chars]
