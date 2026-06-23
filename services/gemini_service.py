import os


class GeminiService:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

    def generate_answer(self, question: str, context: str, has_context: bool) -> str:
        if not self.api_key:
            return (
                "A aplicação está funcionando, mas a variável GEMINI_API_KEY ainda não foi configurada. "
                "Adicione sua chave no arquivo .env para ativar as respostas com IA generativa."
            )

        try:
            import google.generativeai as genai
        except ImportError:
            return (
                "A biblioteca google-generativeai não está instalada. "
                "Execute: pip install -r requirements.txt"
            )

        try:
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(self.model_name)
            prompt = self._build_prompt(question, context, has_context)
            response = model.generate_content(prompt)

            return response.text.strip()
        except Exception as error:
            return f"Não foi possível gerar a resposta com IA no momento. Detalhes: {error}"

    def _build_prompt(self, question: str, context: str, has_context: bool) -> str:
        context_instruction = (
            "Use prioritariamente o contexto encontrado nas fontes abaixo."
            if has_context
            else "Nenhuma fonte relevante foi encontrada. Responda como especialista, deixando claro quando estiver usando conhecimento geral."
        )

        return f"""
Você é um assistente técnico especializado em documentação, suporte e automação de atendimento.

Regras:
- Responda em português do Brasil.
- Seja claro, objetivo e didático.
- Organize a resposta em passos quando fizer sentido.
- Não invente que consultou fontes se não houver contexto.
- Quando houver contexto, use-o como base principal.
- Se a pergunta for técnica, traga uma resposta prática e aplicável.

{context_instruction}

Contexto encontrado:
{context}

Pergunta do usuário:
{question}

Resposta:
""".strip()
