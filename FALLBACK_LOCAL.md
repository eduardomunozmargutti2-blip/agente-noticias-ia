# 🆓 Guia: Usar o Projeto SEM Custo (Fallback Local)

Se você **não tem chave OpenAI** ou está **sem tokens**, este projeto oferece um fallback totalmente **gratuito** usando um modelo de IA local.

## ⚡ Quick Start (5 minutos)

### 1️⃣ Instalar transformers + torch CPU

```powershell
# Já deve estar com venv ativado (.venv)
pip install transformers torch
```

**Primeira execução vai baixar ~500MB do modelo `distilgpt2` — depois roda localmente, sem custos.**

### 2️⃣ Deixar a chave OpenAI vazia (no `.env`)

```dotenv
OPENAI_API_KEY=
LOCAL_MODEL=distilgpt2
OPENAI_MODEL=gpt-3.5-turbo
```

Ou simplesmente **não configure nenhuma chave** — a aplicação detectará automaticamente e usará o fallback.

### 3️⃣ Iniciar o servidor

```powershell
python run.py
```

### 4️⃣ Testar o endpoint

```powershell
curl.exe -X POST http://localhost:8080/llm-test `
  -H "Content-Type: application/json" `
  -d '{"prompt":"Escreva uma manchete sobre inteligência artificial"}'
```

**Resposta esperada (via local):**
```json
{
  "prompt": "Escreva uma manchete sobre inteligência artificial",
  "result": "IA Abre Novas Possibilidades no Mercado Tech"
}
```

---

## 📊 Comparação: OpenAI vs Local

| Critério | OpenAI (Pago) | Local (Grátis) |
|----------|---------------|----------------|
| **Custo** | Pago (USD) | **0 custo** |
| **Velocidade** | ~1-2 segundos | ~5-10 segundos |
| **Qualidade** | Excelente | Básica/Aceitável |
| **Internet** | Necessário | Não necessário |
| **Privacidade** | Cloud (OpenAI vê dados) | **Local (ninguém vê)** |

---

## 🔧 Como funciona internamente

Seu código (`app/langchain_integration.py`) tem uma estratégia inteligente:

```python
def generate_short_headline(prompt):
    # 1. Tenta OpenAI (se chave estiver configurada)
    if OPENAI_API_KEY:
        try:
            # Usa OpenAI...
        except "insufficient_quota" or "429":
            # 2. Se não houver tokens, tenta fallback local
            return _local_generate(prompt)
    else:
        # 3. Se não há chave, vai direto para local
        return _local_generate(prompt)
```

**Resultado:** Seu projeto **sempre funciona**, com ou sem API key!

---

## ❓ FAQs

### P: Por que o fallback local é lento?
**R:** Porque roda na CPU, não em GPUs como OpenAI. Distilgpt2 é pequeno (~500MB), mas ainda assim precisa de alguns segundos.

### P: Consigo usar um modelo melhor?
**R:** Sim! Em `config.py`, mude `LOCAL_MODEL`:
```python
LOCAL_MODEL = "gpt2"  # Maior, melhor qualidade (mas +lento)
LOCAL_MODEL = "EleutherAI/gpt-neo-125M"  # Bom balanceamento
```

### P: E se eu quiser só usar OpenAI (sem fallback)?
**R:** Configure a chave no `.env`:
```
OPENAI_API_KEY=sk-sua-chave-aqui
```
Se a chave for válida, o fallback **nunca** será usado.

### P: Posso desabilitar o fallback local?
**R:** Sim, edite `app/langchain_integration.py` e remova a lógica de `_local_generate()`.

### P: Quanto espaço em disco o modelo ocupa?
**R:** ~500MB para distilgpt2. Fica em `~/.cache/huggingface/` (sistema operacional).

---

## 🚀 Próximos passos

- ✅ Use o fallback local para desenvolvimento/prototipagem
- ✅ Quando tiver budget, migre para OpenAI (chave + `.env`)
- ✅ Combine os dois: use OpenAI em produção, local em testes
- ✅ Experimente outros modelos locais

---

## 📞 Suporte

Se tiver problemas:

1. **Erro ao instalar torch?**
   ```powershell
   pip install --index-url https://download.pytorch.org/whl/cpu torch
   ```

2. **Modelo não baixa?**
   Pode ser firewall. Tente:
   ```powershell
   set HF_HOME=C:\models
   # Depois re-execute seu código
   ```

3. **PC lento demais?**
   Reduza `max_tokens` em `app/langchain_integration.py` (ex: 20 em vez de 60).

---

**Aproveite seu projeto grátis! 🎉**

