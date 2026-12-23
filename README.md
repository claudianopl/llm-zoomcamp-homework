<h1 align="center">
  LLM Zoomcamp
</h1>

<p align="center">
  <strong>Exercícios, soluções e projetos desenvolvidos ao longo do curso.</strong>
</p>

<p align="center">
  <a href="#-sobre">Sobre</a> |
  <a href="#-requisitos">Requisitos</a> |
  <a href="#-tecnologias">Tecnologias</a> |
  <a href="#-como-executar">Como executar</a> |
  <a href="#-licença">Licença</a>
</p>

## 🚀 Sobre

Este repositório reúne as soluções e os experimentos que desenvolvi durante o **[LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)**. Aqui registro minha evolução prática na construção de aplicações com modelos de linguagem, incluindo exercícios de recuperação de informação (RAG) e agentes.

O conteúdo será atualizado conforme eu avançar pelo curso.

## 📚 Requisitos

- [Git](https://git-scm.com/) para clonar o repositório.
- [Python 3.13 ou superior](https://www.python.org/).
- [uv](https://docs.astral.sh/uv/) para gerenciar o ambiente e as dependências.
- Credenciais de serviços externos, quando solicitadas por um exercício.

## 🚀 Tecnologias

- [Python](https://www.python.org/)
- [Jupyter](https://jupyter.org/)
- [LangChain](https://www.langchain.com/)
- [OpenAI API](https://platform.openai.com/)
- [minsearch](https://github.com/alexeygrigorev/minsearch)
- [Ruff](https://docs.astral.sh/ruff/) para linting

## ⚙️ Como executar

```bash
# Clonar o repositório
git clone https://github.com/claudianopl/llm-zoomcamp-homework.git

# Navegar para o projeto
cd llm-zoomcamp-homework
```

### Executando os exercícios do módulo 01

```bash
# Navegar para o módulo
cd module-01

# Criar o arquivo de variáveis de ambiente a partir do exemplo
cp .env.example .env

# Instalar as dependências
uv sync

# Iniciar o JupyterLab
uv run jupyter lab
```

Antes de executar os notebooks, preencha `module-01/.env` com seus valores para `OPENAI_API_KEY` e `OPENAI_BASE_URL`, substituindo os valores de exemplo. Não compartilhe nem versione esse arquivo. Abra os notebooks em `module-01/src/` e execute as células na ordem.

## 📓 Conteúdo atual

- `module-01/src/rag-exercise.ipynb` — exercícios de RAG.
- `module-01/src/agentic-exercise.ipynb` — exercícios com agentes.
- `module-01/src/` — módulos auxiliares de recuperação, indexação e prompts.

## 📝 Licença

Distribuído sob a licença MIT. Consulte [LICENSE](./LICENSE) para ver os termos.

---

Feito com 💜 durante o LLM Zoomcamp.
