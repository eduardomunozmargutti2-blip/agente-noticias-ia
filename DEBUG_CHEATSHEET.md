# 🐛 DEBUGGING CHEAT SHEET

Referência rápida de debugging para colar na parede! 📌

---

## ⚡ QUICK START (30 segundos)

```powershell
# 1. Abrir arquivo debug_run.py no PyCharm
# 2. Clique direito → Debug 'debug_run'
# 3. Clique na margem esquerda de uma linha (ponto 🔴)
# 4. Em outro terminal: curl.exe -X POST http://localhost:8080/llm-test -H "Content-Type: application/json" -d '{"prompt":"test"}'
# 5. Pronto! Debugger parou no breakpoint
```

---

## 🎮 ATALHOS DE TECLADO

```
F10  = Step Over (próxima linha, não entra em função)
F11  = Step Into (entra em função)
F9   = Resume (continua até próximo breakpoint)
Shift+F11 = Step Out (sai de função)
Ctrl+F8   = Run to Cursor
```

---

## 📁 ARQUIVOS PARA USAR

```
run.py           ← Servidor normal
debug_run.py     ← Servidor com hot-reload + debug
tests/debug_transformers.py  ← Testa fallback local
tests/debug_openai.py        ← Testa OpenAI
```

---

## 🐍 CÓDIGO: Adicionar Breakpoint

**Opção 1: Visual (PyCharm)**
```python
# Clique na margem esquerda de qualquer linha
# Aparece ponto vermelho 🔴
# Pronto!
```

**Opção 2: Direto no código**
```python
breakpoint()  # Pausa aqui quando rodar!
```

**Opção 3: Condicional**
```python
breakpoint() if len(prompt) > 100 else None  # Só pausa se maior que 100
```

---

## 📊 PAINÉIS DO PYCHARM

```
┌─────────────────────────────────┐
│ EDITOR (seu código)             │
│                                 │
│ def foo():                      │
│     breakpoint()  ← Clique aqui │
│     x = 5                       │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ VARIABLES (esquerda)            │
│ ├─ self                         │
│ ├─ args                         │
│ ├─ x = 5                        │
│ ├─ prompt = "teste"             │
│ └─ ...                          │
└─────────────────────────────────┘

┌─────────────────────────────────┐
│ DEBUGGER CONSOLE (baixo)        │
│ >>> p x                         │
│ 5                               │
│ >>> p type(prompt)              │
│ <class 'str'>                   │
└─────────────────────────────────┘
```

---

## 🐛 LOGGING RÁPIDO

```python
import logging

logger = logging.getLogger(__name__)

# Adicionar ao código
logger.debug("🔍 Debug: " + str(variavel))
logger.info("✓ Informação")
logger.warning("⚠️ Aviso")
logger.error("❌ Erro")
logger.exception("Exception detail")
```

---

## 🧪 COMANDOS PARA TESTAR

```powershell
# GET /health (verificar se está vivo)
curl.exe http://localhost:8080/health

# POST /llm-test (gerar manchete)
curl.exe -X POST http://localhost:8080/llm-test `
  -H "Content-Type: application/json" `
  -d '{"prompt":"Escreva uma manchete sobre tecnologia"}'

# Acessar Swagger docs
http://localhost:8080/docs
```

---

## 📋 DEBUGGING CHECKLIST

```
□ Venv ativado? (.venv visible)
□ Dependências instaladas? (pip install -r requirements.txt)
□ Rodou com DEBUG? (não RUN)
□ Breakpoint é vermelho 🔴? (não cinza)
□ Fez requisição HTTP? (curl ou navegador)
□ Painel Variables visível? (View → Tool Windows)
□ Consegue navegar F10/F11? (testou?)
```

---

## ⚡ 3 SCRIPTS DE DEBUG PRONTOS

```powershell
# 1. Testar fallback local (transformers)
python tests/debug_transformers.py

# 2. Testar OpenAI
python tests/debug_openai.py

# 3. Rodar servidor com hot-reload
python debug_run.py
```

---

## 🐛 CENÁRIOS COMUNS

### Cenário 1: Debugar Geração de Manchete
```python
# app/langchain_integration.py, linha 75
def generate_short_headline(prompt):
    breakpoint()  # ← Adicione aqui
    # ...resto do código
```

### Cenário 2: Debugar Fallback
```python
# app/langchain_integration.py, linha 85
def _local_generate(prompt):
    breakpoint()  # ← Pausa na geração local
    # ...resto do código
```

### Cenário 3: Debugar OpenAI
```python
# app/langchain_integration.py, linha 65
response = client.chat.completions.create(
    model=OPENAI_MODEL,
    breakpoint()  # ← Pausa antes de chamar
    # ...resto
```

---

## 🔍 INSPECIONAR VARIÁVEIS

**No Debugger Console:**

```python
# Ver valor
p variavel

# Ver tipo
p type(variavel)

# Ver atributos de objeto
p vars(objeto)

# Ver métodos
p dir(objeto)

# Ver tamanho
p len(lista_ou_string)

# Ver dicionário
p dicionario.keys()
p dicionario.values()

# Ver conteúdo JSON
import json
p json.dumps(dados, indent=2)
```

---

## 🆘 ERROS RÁPIDOS

```
❌ "Breakpoint não pausa"
✅ Rodou com DEBUG? (F5 ou direito → Debug, não Ctrl+F5)

❌ "ModuleNotFoundError"
✅ Python Interpreter aponta para .venv? 
   (File → Settings → Python Interpreter)

❌ "ImportError ao debugar"
✅ Dependências instaladas? (pip install -r requirements.txt)

❌ "Não vejo logs"
✅ Console visível? (View → Tool Windows → Debug)

❌ "Uvicorn não recarrega"
✅ Use debug_run.py em vez de run.py
```

---

## 📚 DOCUMENTAÇÃO COMPLETA

```
Leia: DEBUG_QUICK.md (2 min)
Leia: DEBUGGING.md (10 min)
```

---

## 🎯 QUICK REFERENCE TABLE

| Necessidade | Arquivo | Comando |
|---|---|---|
| Debug visual | `debug_run.py` | Clique direito → Debug |
| Debug simples | Qualquer | Adicionar `breakpoint()` |
| Testar fallback | `tests/debug_transformers.py` | `python tests/debug_transformers.py` |
| Testar OpenAI | `tests/debug_openai.py` | `python tests/debug_openai.py` |
| Hot-reload + debug | `debug_run.py` | `python debug_run.py` |

---

## 🚀 COMECE EM 1 MINUTO

```
1. Clique direito em debug_run.py
2. Selecione Debug 'debug_run'
3. Clique na margem esquerda (ponto 🔴)
4. Terminal: curl.exe -X POST http://localhost:8080/llm-test -H "Content-Type: application/json" -d '{"prompt":"test"}'
5. Use F10/F11 para navegar
```

**Pronto! 🐛✅**

---

**Print this page! 📌**

