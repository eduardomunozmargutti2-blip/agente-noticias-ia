# 🐛 DEBUGGING - QUICK REFERENCE

Guia rápido de como debugar a aplicação.

---

## ⚡ OPÇÃO 1: Debugging Visual (PyCharm) - RECOMENDADO

### Passo 1: Adicionar Breakpoint
1. Abra arquivo (ex: `app/langchain_integration.py`)
2. Clique na margem esquerda (gutter) de uma linha
3. Deve aparecer um ponto vermelho 🔴

### Passo 2: Rodar com Debug
1. Clique direito em `run.py` (ou `debug_run.py`)
2. Selecione **"Debug 'run'"** (não "Run"!)
3. Servidor inicia e aguarda breakpoint

### Passo 3: Trigger Breakpoint
```powershell
# Em outro PowerShell:
curl.exe -X POST http://localhost:8080/llm-test `
  -H "Content-Type: application/json" `
  -d '{"prompt":"teste"}'
```

### Passo 4: Usar Debugger
- **F10** = Próxima linha (step over)
- **F11** = Entra em função (step into)
- **F9** = Continua até próximo breakpoint (resume)
- Painel "Variables" mostra todos os valores
- Painel "Debugger Console" permite escrever comandos Python

---

## 📝 OPÇÃO 2: Debugging com Logging

### Adicionar logs no código:

```python
import logging

logger = logging.getLogger(__name__)

def generate_short_headline(prompt: str):
    logger.debug(f"🔍 Prompt recebido: {prompt}")
    logger.info(f"📍 Processando...")
    try:
        # seu código
        logger.debug(f"✓ Sucesso")
    except Exception as e:
        logger.error(f"❌ Erro: {e}")
```

### Rodar com logs:
```powershell
python debug_run.py
# Logs aparecem em tempo real no terminal
```

---

## 🚀 OPÇÃO 3: Scripts de Debug Prontos

### Teste Transformers (fallback local):
```powershell
python tests/debug_transformers.py
```
✅ Verifica se distilgpt2 está funcionando

### Teste OpenAI:
```powershell
python tests/debug_openai.py
```
✅ Verifica se sua chave OpenAI funciona

### Rodar com Hot-Reload:
```powershell
python debug_run.py
```
✅ Recarrega automaticamente quando arquivo mudar

---

## 🔧 OPÇÃO 4: Debugger Interativo (pdb)

### Adicione breakpoint no código:

```python
def generate_short_headline(prompt: str):
    breakpoint()  # ← Pausa aqui!
    # resto do código
```

### Rodar:
```powershell
python run.py
# Quando parar, aparece (Pdb) prompt no terminal
```

### Comandos pdb:
```
n  = próxima linha
s  = step into
c  = continue
p variavel = print variável
l  = listar código
h  = help
```

---

## 🌐 OPÇÃO 5: Teste com Postman/Curl

### Curl (terminal):
```powershell
# GET /health
curl.exe http://localhost:8080/health

# POST /llm-test
curl.exe -X POST http://localhost:8080/llm-test `
  -H "Content-Type: application/json" `
  -d '{"prompt":"Teste de manchete"}'
```

### Postman (visual):
1. Baixe Postman: https://www.postman.com/downloads/
2. Crie requisição POST
3. URL: `http://localhost:8080/llm-test`
4. Body → raw JSON:
   ```json
   {"prompt":"Teste"}
   ```
5. Clique "Send"

---

## 📚 DOCUMENTAÇÃO COMPLETA

Leia: `DEBUGGING.md` para guia detalhado com todas as opções.

---

## 🎯 RECOMENDAÇÃO PARA COMEÇAR

1. **Abra `debug_run.py`** no PyCharm
2. **Clique direito → Debug** 'debug_run'
3. **Adicione breakpoint** em uma linha
4. **Faça requisição** com curl
5. **Use F10/F11** para navegar

---

## ✅ VERIFICAÇÃO RÁPIDA

```powershell
# Terminal 1: Iniciar servidor
python run.py

# Terminal 2: Testar
curl.exe http://localhost:8080/health
# Deve retornar: {"status":"ok"}

curl.exe -X POST http://localhost:8080/llm-test `
  -H "Content-Type: application/json" `
  -d '{"prompt":"test"}'
# Deve retornar resposta JSON com manchete
```

---

**Leia `DEBUGGING.md` para opções avançadas! 🐛**

