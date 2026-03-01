# agente-noticias-ia

API integrada com OpenAI para geração de manchetes de notícias.

Este repositório contém um projeto Python mínimo que integra FastAPI com a API moderna do OpenAI e expõe um endpoint de teste para validar a integração.

## Conteúdo criado

- `run.py` - Entrypoint para subir a aplicação (porta 8080)
- `app/` - Código da aplicação
  - `app/main.py` - FastAPI app e endpoints
  - `app/langchain_integration.py` - Função que chama a API OpenAI
  - `app/config.py` - Configurações carregadas do `.env`
- `.env.example` - Exemplo de variáveis de ambiente
- `requirements.txt` - Dependências do projeto
- `tests/test_request.py` - Exemplo simples para testar o endpoint

Requisitos

- Python 3.8+
- Uma chave válida da OpenAI (defina `OPENAI_API_KEY`)

## Instalação

1. Clone o repositório ou trabalhe nesta pasta localmente.

2. **Crie e ative um ambiente virtual Python** (venv):

Um ambiente virtual isola as dependências do projeto, evitando conflitos com outras versões do sistema.

```powershell
# Criar o ambiente virtual
python -m venv .venv

# Ativar o ambiente virtual (PowerShell)
.\.venv\Scripts\Activate.ps1
```

**Nota:** Se você estiver usando CMD em vez de PowerShell:
```cmd
.venv\Scripts\activate.bat
```

Após ativar, você verá `(.venv)` no início da linha do terminal.

3. Instale as dependências:

```powershell
pip install -r requirements.txt
```

4. Crie um arquivo `.env` na raiz do projeto com sua chave OpenAI (você pode copiar de `.env.example`):

```
OPENAI_API_KEY=sk-...
```

## 🆓 Usando o Fallback Local (Gratuito - sem custo OpenAI)

Se você não tiver uma chave OpenAI ou estiver sem tokens, a aplicação pode usar um modelo local **distilgpt2** para gerar manchetes **completamente grátis** em sua máquina.

### Instalação das dependências opcionais:

```powershell
pip install transformers torch
```

**Nota:** A primeira execução do fallback local vai baixar o modelo distilgpt2 (~500MB). Depois disso, roda localmente na CPU sem custos.

### Como ativar:

1. **Deixe `OPENAI_API_KEY` vazio** no arquivo `.env`:
```
OPENAI_API_KEY=
LOCAL_MODEL=distilgpt2
OPENAI_MODEL=gpt-3.5-turbo
```

2. Ou simplesmente **não crie a chave** — a aplicação tentará automaticamente o fallback local se:
   - A chave OpenAI não estiver configurada, OU
   - Você receber erro 429 (quota excedida)

### Performance esperada:

| Aspecto | OpenAI | Local (distilgpt2) |
|---------|--------|-------------------|
| **Custo** | Pago (USD) | Grátis (0 custo) |
| **Latência** | Rápido (~1-2s) | Lento (~5-10s CPU) |
| **Qualidade** | Excelente | Aceitável (simples) |
| **Requisitos** | Internet + API Key | CPU local |

1. **Certifique-se que o ambiente virtual está ativado:**

Se você vê `(.venv)` no início da linha do seu terminal, está tudo certo.

2. **Inicie a aplicação:**

```powershell
python run.py
```

A aplicação ficará disponível em `http://localhost:8080`.

## Endpoints principais

- **`GET /health`** - Verifica se a API está no ar.
  ```powershell
  curl.exe http://localhost:8080/health
  ```

- **`POST /llm-test`** - Endpoint de teste que recebe JSON com `{ "prompt": "..." }` e retorna uma manchete gerada pelo OpenAI.
  ```powershell
  curl.exe -X POST http://localhost:8080/llm-test `
    -H "Content-Type: application/json" `
    -d '{"prompt":"Escreva uma manchete curta sobre inteligência artificial"}'
  ```

**Resposta esperada:**
```json
{
  "prompt": "Escreva uma manchete curta sobre inteligência artificial",
  "result": "IA Revoluciona Mercado de Tecnologia com Novos Avanços"
}
```

## Testes rápidos

Depois de subir a aplicação, você pode usar o script de teste fornecido:

```powershell
python tests/test_request.py
```

## Notas de segurança

- Nunca comite a sua chave `OPENAI_API_KEY` em repositórios públicos.
- Para produção, use um gerenciador de segredos e não o arquivo `.env`.

## Próximos passos (sugestões)

- Adicionar suporte a histórico de contexto e memory usando a API OpenAI.
- Implementar caching das respostas.
- Adicionar testes unitários e integração contínua.
