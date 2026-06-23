# Assistente de Documentação com IA

Aplicação web desenvolvida em **Python**, **Flask** e **Gemini API** para consulta inteligente de documentos, links e bases de conhecimento antes da formulação de respostas com IA generativa.

O objetivo do projeto é criar um assistente capaz de apoiar atendimentos, suporte técnico, documentação interna e automação de respostas, sempre priorizando informações encontradas em fontes confiáveis antes de acionar o modelo de IA.

---

## Visão geral

Este projeto funciona como um assistente de consulta e resposta baseado em conhecimento. Antes de responder ao usuário, a aplicação busca informações em documentos, páginas da web e bases previamente configuradas. Quando encontra conteúdo relevante, esse material é enviado para análise da IA, que formula uma resposta mais contextualizada, clara e útil.

Caso nenhuma informação seja encontrada nas fontes consultadas, a IA ainda pode atuar como especialista no tema configurado, gerando uma resposta com base no conhecimento do modelo e nas instruções do sistema.

---

## Objetivo do projeto

O projeto foi criado como estudo prático de uso de IA generativa aplicada a problemas reais de negócio, principalmente em cenários como:

- suporte técnico;
- atendimento automatizado;
- consulta a documentação interna;
- FAQ inteligente;
- análise de bases de conhecimento;
- automação de respostas;
- criação de assistentes especializados;
- apoio a equipes de conteúdo, marketing e operações.

---

## Principais funcionalidades

- Consulta a documentos locais antes de responder.
- Consulta a links e páginas de documentação.
- Extração de conteúdo com BeautifulSoup.
- Integração com API de IA generativa.
- Geração de respostas contextualizadas.
- Uso de Flask para interface e rotas web.
- Possibilidade de configurar bases de conhecimento por tema.
- Estrutura preparada para evoluir para chatbot, API ou ferramenta interna.
- Apoio a fluxos de suporte técnico e atendimento automatizado.

---

## Tecnologias utilizadas

- **Python** — linguagem principal do projeto.
- **Flask** — criação da aplicação web e rotas.
- **Gemini API** — geração de respostas com IA generativa.
- **BeautifulSoup** — extração e leitura de conteúdo HTML.
- **Requests** — requisições HTTP para consulta de páginas.
- **HTML/CSS** — interface inicial da aplicação.
- **python-dotenv** — gerenciamento de variáveis de ambiente.
- **Git/GitHub** — versionamento e publicação do projeto.

---

## Como funciona

O fluxo principal da aplicação segue esta lógica:

1. O usuário envia uma pergunta.
2. A aplicação consulta documentos locais e/ou links cadastrados.
3. O conteúdo encontrado é limpo, organizado e preparado.
4. O contexto relevante é enviado para a IA generativa.
5. A IA analisa as informações e formula uma resposta.
6. A resposta é exibida ao usuário de forma clara e objetiva.

Fluxo resumido:

```text
Pergunta do usuário
        ↓
Busca em documentos e links
        ↓
Extração e limpeza do conteúdo
        ↓
Envio do contexto para a IA
        ↓
Resposta contextualizada
```

---

## Estrutura sugerida do projeto

```text
assistente-documentacao-ia/
│
├── app.py
├── requirements.txt
├── .env.example
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
├── documentos/
│   └── base_conhecimento.txt
│
├── services/
│   ├── ia_service.py
│   ├── web_scraper.py
│   └── document_reader.py
│
└── utils/
    └── text_cleaner.py
```

---

## Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/assistente-documentacao-ia.git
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

No Linux/Mac:

```bash
source venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Configure as variáveis de ambiente

Crie um arquivo `.env` com base no `.env.example`:

```env
GEMINI_API_KEY=sua_chave_da_api_gemini
FLASK_ENV=development
FLASK_DEBUG=True
```

### 6. Execute a aplicação

```bash
python app.py
```

A aplicação ficará disponível em:

```text
http://localhost:5000
```

---

## Exemplo de uso

O usuário pode perguntar algo como:

```text
Como configurar um chatbot no WhatsApp?
```

A aplicação irá:

1. buscar o tema nos documentos e links cadastrados;
2. extrair os trechos mais relevantes;
3. enviar o contexto para a IA;
4. retornar uma resposta organizada, explicativa e adaptada à pergunta.

---

## Exemplo de resposta esperada

```text
Para configurar um chatbot no WhatsApp, primeiro é necessário conectar o canal à plataforma utilizada, validar o número, criar o fluxo de atendimento e definir as mensagens automáticas. Também é importante configurar respostas para perguntas frequentes, regras de transferência para atendimento humano e testes antes da publicação.
```

---

## Possíveis aplicações práticas

Este projeto pode ser adaptado para diferentes cenários, como:

- assistente interno para empresas;
- central de ajuda inteligente;
- chatbot para suporte técnico;
- consulta automatizada a manuais;
- assistente para documentação de produtos;
- apoio a equipes de atendimento;
- ferramenta de treinamento para novos colaboradores;
- automação de respostas em canais digitais.

---

## Diferenciais do projeto

- Prioriza fontes de conhecimento antes de gerar respostas.
- Une busca, leitura, análise e geração de texto com IA.
- Pode ser adaptado para diferentes bases documentais.
- Possui potencial de integração com CRMs, chatbots e plataformas de atendimento.
- Demonstra aplicação prática de IA generativa em automação de processos.

---

## Melhorias futuras

- Upload de arquivos PDF, DOCX e TXT.
- Busca semântica com embeddings.
- Banco vetorial para recuperação de contexto.
- Autenticação de usuários.
- Histórico de conversas.
- Painel administrativo para cadastro de fontes.
- Integração com WhatsApp, Telegram ou webchat.
- Integração com Zoho CRM, SendPulse ou outras plataformas.
- Deploy em ambiente cloud.
- Testes automatizados.

---

## Aprendizados aplicados

Durante o desenvolvimento deste projeto, foram trabalhados conceitos como:

- consumo de APIs de IA generativa;
- criação de aplicações web com Flask;
- raspagem e leitura de conteúdo web;
- organização de contexto para prompts;
- automação de respostas;
- estruturação de projetos Python;
- uso de variáveis de ambiente;
- boas práticas de versionamento com Git.

---

## Status do projeto

Projeto pessoal em desenvolvimento, criado para estudo e aplicação prática de IA generativa em automação, suporte técnico e consulta a bases de conhecimento.

---

## Autor

**Aguinaldo Borges**  
Desenvolvedor Full Stack Pleno

Foco em desenvolvimento web, automações, integrações, WordPress, CRM, Python e IA generativa aplicada a problemas reais de negócio.
