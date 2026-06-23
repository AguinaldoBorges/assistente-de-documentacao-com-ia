# Assistente de Documentação com IA

<p align="center">
  <img src="assets/screen.png" alt="Preview do Assistente de Documentação com IA" width="800">
</p>

Aplicação web desenvolvida com **Python**, **Flask** e **Gemini API** para consultar documentos, links e bases de conhecimento antes de formular respostas com IA generativa.

O projeto foi criado para apoiar cenários como suporte técnico, atendimento automatizado, consulta a documentação interna, FAQs inteligentes e automação de respostas.

---

## Principais recursos

<p align="center">
  <img src="assets/screen-3-mobile.png" alt="Preview do Assistente de Documentação com IA" width="175" height="355" style="padding:5px;">
  <img src="assets/screen-2.png" alt="Preview do Assistente de Documentação com IA" width="540" height="355" style="padding:5px;">
</p>

- Interface web simples e responsiva.
- Consulta a documentos locais antes de responder.
- Consulta a URLs cadastradas como base de conhecimento.
- Extração de conteúdo web com BeautifulSoup.
- Integração com Gemini API.
- Respostas contextualizadas com base nas fontes encontradas.
- Fallback inteligente quando nenhuma fonte é encontrada.
- Estrutura organizada em camadas, seguindo boas práticas e Clean Code.

---

## Tecnologias utilizadas

- Python
- Flask
- Gemini API
- BeautifulSoup
- Requests
- HTML
- CSS
- JavaScript
- python-dotenv

---

## Estrutura do projeto

```text
assistente-documentacao-ia/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── config/
│   └── sources.txt
│
├── documentos/
│   └── base_conhecimento.txt
│
├── services/
│   ├── __init__.py
│   ├── assistant_service.py
│   ├── document_service.py
│   ├── gemini_service.py
│   └── web_service.py
│
├── utils/
│   ├── __init__.py
│   └── text_utils.py
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── main.js
```

---

## Como executar o projeto

### 1. Clone ou extraia o projeto

```bash
cd assistente-documentacao-ia
```

### 2. Crie um ambiente virtual

```bash
python -m venv venv
```

### 3. Ative o ambiente virtual

No Windows:

```bash
venv\Scripts\activate
```

No Linux ou macOS:

```bash
source venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Configure o arquivo `.env`

Copie o arquivo `.env.example` para `.env`:

```bash
copy .env.example .env
```

No Linux ou macOS:

```bash
cp .env.example .env
```

Depois, edite o `.env` e informe sua chave da Gemini API:

```env
GEMINI_API_KEY=sua_chave_da_api_gemini
GEMINI_MODEL=gemini-1.5-flash
```

### 6. Execute a aplicação

```bash
python app.py
```

Acesse no navegador:

```text
http://localhost:5000
```

---

## Como adicionar documentos

Adicione arquivos `.txt`, `.md` ou `.html` dentro da pasta:

```text
documentos/
```

A aplicação irá ler esses arquivos automaticamente e usar o conteúdo como base de conhecimento.

---

## Como adicionar links como base de conhecimento

Edite o arquivo:

```text
config/sources.txt
```

Adicione uma URL por linha:

```text
https://exemplo.com/documentacao
https://exemplo.com/faq
```

Linhas iniciadas com `#` são ignoradas.

---

## Fluxo da aplicação

```text
Pergunta do usuário
        ↓
Busca em documentos locais
        ↓
Busca em links cadastrados
        ↓
Organização do contexto encontrado
        ↓
Envio para a Gemini API
        ↓
Resposta final contextualizada
```

---

## Exemplo de pergunta

```text
Como configurar um chatbot no WhatsApp?
```

A aplicação irá procurar esse assunto nos documentos e links cadastrados. Se encontrar conteúdo relevante, enviará esse contexto para a IA gerar uma resposta mais precisa.

---

## Observações importantes

- Sem a variável `GEMINI_API_KEY`, a aplicação continua abrindo, mas retorna uma mensagem orientando configurar a chave.
- As buscas em links dependem de acesso à internet.
- O projeto usa busca simples por relevância textual. Uma melhoria futura seria adicionar embeddings e banco vetorial.

---

## Melhorias futuras

- Upload de arquivos pela interface.
- Leitura de PDF e DOCX.
- Busca semântica com embeddings.
- Banco vetorial.
- Autenticação de usuários.
- Histórico de conversas.
- Painel administrativo para cadastro de fontes.
- Integração com WhatsApp, Telegram, SendPulse ou Zoho CRM.
- Deploy em Render, Railway, Vercel, Fly.io ou AWS.

---

## Autor

**Aguinaldo Borges**
Desenvolvedor Full Stack Pleno

Foco em desenvolvimento web, integrações, automações, WordPress, CRM, Python e IA generativa aplicada a problemas reais de negócio.
