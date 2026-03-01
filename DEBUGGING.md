# 🐛 GUIA DE DEBUGGING - AGENTE-NOTICIAS-IA

Como debugar sua aplicação FastAPI com breakpoints e outras técnicas.

---

## 🎯 OPÇÃO 1: Debugging com Breakpoints (Recomendado)

### ✅ Método 1: Rodar run.py direto no PyCharm

**Passo 1: Adicione um breakpoint**
1. Abra `app/langchain_integration.py`
2. Clique na linha onde quer parar (ex: linha 75)
3. Clique na margem esquerda (gutter) até aparecer um ponto vermelho 🔴

**Passo 2: Rodar com Debug**
1. Abra `run.py` no editor
2. Clique com botão direito em `run.py`
3. Selecione **"Debug 'run'"** (não "Run")
4. Servidor vai iniciar e parar nos breakpoints

**Passo 3: Testar o endpoint**
```powershell
# Em outro PowerShell/terminal
curl.exe -X POST http://localhost:8080/llm-test `
  -H "Content-Type: application/json" `
  -d '{"prompt":"teste"}'
```

**Passo 4: Usar o Debugger**
Quando pausar no breakpoint:
- F10 = Step over (próxima linha)
- F11 = Step into (entra em função)
- F9 = Resume (continua execução)
- F8 = Run to cursor
- Watch variables = painel "Variables" mostra valores

---

### ✅ Método 2: Debugger com Uvicorn Reload

Se quer hot-reload durante debug:

**Arquivo: `debug_run.py`** (crie este arquivo)
```python
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8080,
        reload=True,  # Hot-reload quando arquivo mudar
        log_level="debug"  # Mostra mais logs
    )
```

Depois rode:
```powershell
# No PyCharm, clique direito em debug_run.py → Debug
# Ou no terminal:
python debug_run.py
```

---

## 🎯 OPÇÃO 2: Debugging com Print/Logging

### ✅ Adicione logs na sua aplicação

**Edite: `app/langchain_integration.py`**

```python
import logging

# Criar logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# Handler para console
handler = logging.StreamHandler()
handler.setLevel(logging.DEBUG)
logger.addHandler(handler)

def generate_short_headline(prompt: str, max_tokens: int = 60) -> str:
    logger.debug(f"🔍 Iniciando geração para prompt: {prompt}")
    
    if OPENAI_API_KEY:
        logger.debug("✓ OpenAI API key encontrada")
        try:
            # ... seu código ...
            logger.debug("✓ Tentando OpenAI")
        except Exception as e:
            logger.error(f"❌ Erro OpenAI: {e}")
    else:
        logger.debug("⚠️ Sem chave OpenAI, usando fallback local")
        # ... fallback ...
```

**Saída será:**
```
🔍 Iniciando geração para prompt: teste
⚠️ Sem chave OpenAI, usando fallback local
✓ Pipeline carregado
```

---

## 🎯 OPÇÃO 3: Debugging com Python Debugger (pdb)

### ✅ Adicione breakpoint() no código

**Edite: `app/langchain_integration.py`**

```python
def generate_short_headline(prompt: str, max_tokens: int = 60) -> str:
    breakpoint()  # ← Pausa aqui quando rodar!
    
    if OPENAI_API_KEY:
        # ... código ...
```

**Como usar:**
```powershell
# Terminal 1: Rodar servidor
python run.py

# Terminal 2: Testar endpoint
curl.exe -X POST http://localhost:8080/llm-test `
  -H "Content-Type: application/json" `
  -d '{"prompt":"teste"}'

# Terminal 1: Vai aparecer (Pdb) prompt
# Comandos:
# n = próxima linha
# s = step into
# c = continue
# p variavel = print variável
# l = listar código
# h = help
```

---

## 🎯 OPÇÃO 4: Debugging com VSCode (alternativa ao PyCharm)

Se usar VSCode em vez de PyCharm:

### Arquivo: `.vscode/launch.json`
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: FastAPI",
            "type": "python",
            "request": "launch",
            "module": "uvicorn",
            "args": [
                "app.main:app",
                "--reload",
                "--host", "0.0.0.0",
                "--port", "8080"
            ],
            "jinja": true,
            "justMyCode": true
        }
    ]
}
```

Depois:
1. Abra qualquer arquivo
2. Adicione breakpoint (F9)
3. Aperte F5 para rodar com debug

---

## 🎯 OPÇÃO 5: Debugging Remoto (Avançado)

Para debugar em outro servidor:

### Instale debugpy:
```powershell
pip install debugpy
```

### Arquivo: `debug_remote.py`
```python
import debugpy
import uvicorn

# Permitir debug remoto na porta 5678
debugpy.listen(("0.0.0.0", 5678))
print("🔍 Debugger aguardando conexão na porta 5678...")
debugpy.wait_for_client()

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8080)
```

Execute e configure IDE para conectar em localhost:5678

---

## 🎯 OPÇÃO 6: Teste com Postman/Insomnia

Para debugar requisições mais complexas:

### Postman
1. Baixe Postman: https://www.postman.com/downloads/
2. Crie nova requisição POST
3. URL: `http://localhost:8080/llm-test`
4. Body (JSON):
   ```json
   {
     "prompt": "Sua pergunta aqui"
   }
   ```
5. Clique "Send" e veja resposta com detalhes

### Insomnia (mais leve)
```powershell
# Instale
choco install insomnia  # Se tiver Chocolatey
# Ou: https://insomnia.rest/download
```

---

## 📊 DEBUGGING ESPECÍFICO: Fallback Local

Se quer debugar o fallback local (transformers):

### Arquivo: `debug_transformers.py`
```python
import logging
from app.langchain_integration import _local_generate
from app.config import LOCAL_MODEL

# Setup logging detalhado
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

if __name__ == '__main__':
    try:
        logger.info(f"🔍 Usando modelo: {LOCAL_MODEL}")
        
        prompt = "Escreva uma manchete sobre inteligência artificial"
        logger.debug(f"Prompt: {prompt}")
        
        result = _local_generate(prompt, max_tokens=20)
        
        logger.info(f"✓ Resultado: {result}")
    except Exception as e:
        logger.exception(f"❌ Erro: {e}")
```

Execute:
```powershell
python debug_transformers.py
```

---

## 📊 DEBUGGING ESPECÍFICO: OpenAI

Se quer debugar chamadas OpenAI:

### Arquivo: `debug_openai.py`
```python
import logging
from app.langchain_integration import generate_short_headline
from app.config import OPENAI_API_KEY, OPENAI_MODEL

# Setup logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

if __name__ == '__main__':
    logger.info(f"API Key configurada: {bool(OPENAI_API_KEY)}")
    logger.info(f"Modelo: {OPENAI_MODEL}")
    
    try:
        prompt = "Escreva uma manchete sobre tecnologia"
        logger.debug(f"🔍 Enviando para OpenAI: {prompt}")
        
        result = generate_short_headline(prompt)
        
        logger.info(f"✓ OpenAI respondeu: {result}")
    except Exception as e:
        logger.error(f"❌ Erro OpenAI: {e}", exc_info=True)
```

Execute:
```powershell
# Certifique-se que tem OPENAI_API_KEY no .env
python debug_openai.py
```

---

## 🛠️ DEBUGGING NO PYCHARM (Passo-a-Passo Detalhado)

### 1. Configurar Interpreter
1. File → Settings → Project → Python Interpreter
2. Selecione `.venv`
3. Clique OK

### 2. Adicionar Breakpoint
1. Abra arquivo (ex: `app/langchain_integration.py`)
2. Clique na linha (ex: 75)
3. Clique na margem esquerda vermelha 🔴

### 3. Rodar com Debug
1. Clique direito em `run.py`
2. Selecione **Debug 'run'** (não Run)

### 4. Painel de Debug
Quando parar no breakpoint:

**Variables** (esquerda):
- Mostra valor de cada variável
- `self`, `args`, `locals`, `globals`

**Debugger Console** (baixo):
- Escreva comandos Python
- `p variavel` = print
- `p len(lista)` = tamanho
- `p dicionario.keys()` = chaves

**Frames** (esquerda):
- Mostra call stack
- Clique para ver cada nível

### 5. Controles de Debug
- **F10**: Step Over (próxima linha, não entra em funções)
- **F11**: Step Into (entra em funções)
- **Shift+F11**: Step Out (sai de função)
- **F9**: Resume (continua até próximo breakpoint)
- **Ctrl+F8**: Run to Cursor (corre até onde está cursor)

### 6. Conditional Breakpoints
Para parar só se condição for verdadeira:

1. Clique direito no ponto vermelho
2. Selecione **Edit Breakpoint**
3. Digite condição (ex: `len(prompt) > 5`)
4. OK

---

## 📋 CHECKLIST DE DEBUGGING

- [ ] Venv está ativado? (`.venv` visible no terminal)
- [ ] Dependencies instaladas? (`pip install -r requirements.txt`)
- [ ] PyCharm Python Interpreter aponta para `.venv`?
- [ ] Breakpoint é um ponto vermelho 🔴 (não laranja)?
- [ ] Rodou com **Debug** (não Run)?
- [ ] Fez requisição HTTP para trigger breakpoint?
- [ ] Panels de Debug estão visíveis?

---

## 🚨 ERROS COMUNS NO DEBUGGING

### Erro: "Breakpoint não para"
**Solução:**
- Certifique-se que rodou com **Debug** (F5 ou direito → Debug)
- Não com **Run** (Ctrl+F5 ou direito → Run)
- Breakpoint deve ser 🔴 vermelho, não ⭕ cinza

### Erro: "ImportError ao debugar"
**Solução:**
1. Verifique se Python Interpreter aponta para `.venv`
2. File → Settings → Python Interpreter → `.venv`

### Erro: "Uvicorn não recarrega mudanças"
**Solução:**
- Use `debug_run.py` com `reload=True`
- Ou pare debugger (Shift+F5) e reinicie (F5)

### Erro: "Não vejo logs/prints"
**Solução:**
- Console está visível? (View → Tool Windows → Debug)
- Logs estão visíveis em "Debugger Console"
- Use `logger.debug()` em vez de `print()`

---

## 💡 DICAS PROFISSIONAIS

### 1. Breakpoints Condicionais
```python
# Só para em certos prompts
breakpoint() if len(prompt) > 100 else None
```

### 2. Logging Estruturado
```python
import json

logger.debug(f"Request: {json.dumps({
    'prompt': prompt,
    'max_tokens': max_tokens
}, indent=2)}")
```

### 3. Debugar Async Code
```python
# Se usar async, PyCharm debugger funciona normalmente
# Breakpoint em async functions também funciona
```

### 4. Inspeccionar Objetos Complexos
```python
# No Debugger Console:
p vars(objeto)  # Ver atributos
p dir(objeto)   # Ver métodos
p type(objeto)  # Ver tipo
```

---

## 📚 RESUMO RÁPIDO

| Situação | Use |
|----------|-----|
| Debug visual no PyCharm | **Opção 1** (Breakpoints) |
| Logs detalhados | **Opção 2** (Logging) |
| Debug simples rápido | **Opção 3** (pdb) |
| Debug no VSCode | **Opção 4** (.vscode) |
| Debug remoto | **Opção 5** (debugpy) |
| Testar requisições | **Opção 6** (Postman) |

---

## 🎯 RECOMENDAÇÃO

**Para começar:**
1. Use **Opção 1** (Breakpoints no PyCharm)
   - Mais intuitivo
   - Visual
   - Poderoso

2. Se quiser logs:
   - Combine com **Opção 2**
   - Adicione `logger.debug()` no código

3. Para testes rápidos:
   - Use **Opção 6** (Postman)
   - Mais fácil que curl

---

**Happy Debugging! 🐛🔧**

