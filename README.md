# FAQ RAG Chatbot - TechHelp Solutions

Sistema de chatbot de FAQ baseado em RAG (Retrieval-Augmented Generation) que responde perguntas de clientes da TechHelp Solutions usando apenas informações dos documentos da empresa.

## Arquitetura

O sistema segue a arquitetura RAG clássica com **retrieval híbrido**:

1. **Document Loading & Splitting** — Carrega documentos TXT/PDF e divide em chunks usando `RecursiveCharacterTextSplitter`
2. **Embeddings & Vector Store** — Gera embeddings locais com HuggingFace (`all-MiniLM-L6-v2`) e armazena no ChromaDB
3. **Hybrid Retrieval** — Combina BM25 (busca lexical) + ChromaDB com MMR (busca semântica diversificada)
4. **Geração de Resposta** — LLM via Groq API (`openai/gpt-oss-20b`) responde com base apenas no contexto recuperado

### Por que Hybrid Retrieval?

- **BM25** é excelente para correspondências exatas de palavras-chave (ex: "RPO", "escalonamento P1", "phishing")
- **ChromaDB (MMR)** captura relações semânticas (ex: "custa" → "Preço mensal: R$ 4.500,00")
- **Normalização de acentos** garante que "preco" encontre "Preço"
- **Deduplicação** evita chunks repetidos no contexto enviado ao LLM

## Tecnologias Utilizadas

- **Python 3.10+**
- **LangChain** — Framework de orquestração RAG
- **ChromaDB** — Vector store local
- **BM25Retriever** — Busca lexical
- **HuggingFace Embeddings** — Embeddings locais (`all-MiniLM-L6-v2`)
- **Groq API** — LLM inference (`openai/gpt-oss-20b`)
- **Streamlit** — Interface web

## Estrutura do Projeto
faq-rag-chatbot/
├── app/
│   └── streamlit_app.py      # Interface web do chatbot
├── data/
│   ├── raw/                  # Documentos base (TXT)
│   │   ├── backup_recuperacao.txt
│   │   ├── catalogo_servicos.txt
│   │   ├── escalonamento_chamados.txt
│   │   ├── faq_geral.txt
│   │   ├── guia_seguranca.txt
│   │   ├── manual_produto.txt
│   │   ├── onboarding_clientes.txt
│   │   ├── politica_privacidade.txt
│   │   ├── politica_reembolso.txt
│   │   └── termos_de_servico.txt
│   └── chroma/               # Vector store (auto-gerado)
├── src/
│   ├── init.py
│   ├── document_loader.py    # Carregamento e split de documentos
│   ├── embeddings.py         # Configuração de embeddings
│   ├── generator.py          # LLM e geração de respostas
│   ├── pipeline.py           # Orquestração do pipeline RAG
│   ├── retriever.py          # Hybrid retrieval (BM25 + ChromaDB)
│   └── vector_store.py       # Configuração do ChromaDB
├── notebooks/
│   └── exploration.ipynb     # Análises exploratórias
├── tests/
│   └── test_retriever.py     # Testes do retriever
├── .env.example              # Template de variáveis de ambiente
├── .gitignore
├── README.md
└── requirements.txt


## Como Rodar Localmente

### Pré-requisitos

- Python 3.10 ou superior
- Conta no [Groq Console](https://console.groq.com/) para obter a API key

### Passo a Passo

Código
## Como Rodar Localmente

### Pré-requisitos

- Python 3.10 ou superior
- Conta no [Groq Console](https://console.groq.com/) para obter a API key

### Passo a Passo

1. **Clone o repositório:**
```bash
```bash
git clone https://github.com/Math140305/faq-rag-chatbot.git
cd faq-rag-chatbot

Crie e ative o ambiente virtual:
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

Instale as dependências:
pip install -r requirements.txt

Configure as variáveis de ambiente:
# Copie o arquivo de exemplo
copy .env.example .env
# Edite o .env e adicione sua GROQ_API_KEY

Execute o pipeline (teste rápido):
python -c "from src.pipeline import RAGPipeline; p = RAGPipeline(); print(p.ask('Quanto custa o plano Premium?'))"

Inicie a interface web:
streamlit run app/streamlit_app.py

Funcionalidades
Retrieval Híbrido (BM25 + ChromaDB) — Combina busca lexical e semântica
Normalização de Acentos — Busca case-insensitive e accent-insensitive
Deduplicação de Chunks — Evita redundância no contexto do LLM
MMR (Maximum Marginal Relevance) — Diversifica resultados semânticos
Recusa Inteligente — Quando a informação não está nos documentos, responde "Não possuo essa informação" em vez de alucinar
Interface Web — Chat interativo via Streamlit
Múltiplos Documentos — Suporta TXT e PDF

Resultados de TesteO sistema foi testado com 25 perguntas em 7 categorias:
CategoriaPerguntasResultadoPlanos e Preços5✅ Todas corretasSuporte e Chamados5✅ Todas corretasOnboarding3✅ Todas corretasSegurança e Backup5✅ Todas corretasReembolso2✅ Todas corretasTermos de Serviço2✅ Todas corretasFora do escopo3✅ Recusa correta

LicençaEste projeto foi desenvolvido para fins educacionais.









































CategoriaPerguntasResultadoPlanos e Preços5✅ Todas corretasSuporte e Chamados5✅ Todas corretasOnboarding3✅ Todas corretasSegurança e Backup5✅ Todas corretasReembolso2✅ Todas corretasTermos de Serviço2✅ Todas corretasFora do escopo3✅ Recusa correta










































CategoriaPerguntasResultadoPlanos e Preços5✅ Todas corretasSuporte e Chamados5✅ Todas corretasOnboarding3✅ Todas corretasSegurança e Backup5✅ Todas corretasReembolso2✅ Todas corretasTermos de Serviço2✅ Todas corretasFora do escopo3✅ Recusa corretaLicençaEste projeto foi desenvolvido para fins educacionais.AutorMath140305 — GitHubCódigo
Depois de colar, clique em **Commit changes**. O README vai renderizar com formatação completa no GitH
