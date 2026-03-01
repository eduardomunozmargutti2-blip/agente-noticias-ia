# ⚡ QUICK START CARD

Guarde este arquivo para referência rápida!

---

## 🚀 INICIAR EM 30 SEGUNDOS

```powershell
# 1. Abra PowerShell
cd C:\git\agente-noticias-ia

# 2. Ative venv
.\.venv\Scripts\Activate.ps1

# 3. Inicie servidor
python run.py

# Pronto! Servidor rodando em http://localhost:8080
```

---

## 🧪 TESTAR (em outro PowerShell)

```powershell
# GET /health (verifica se API está no ar)
curl.exe http://localhost:8080/health

# POST /llm-test (gera manchete)
curl.exe -X POST http://localhost:8080/llm-test `
  -H "Content-Type: application/json" `
  -d '{"prompt":"inteligencia artificial"}'
```

---

## 💰 OPÇÕES DE USO

### OPÇÃO 1: Grátis (Fallback Local)
- Deixe `.env` vazio ou sem `OPENAI_API_KEY`
- Modelo local (distilgpt2) roda em CPU
- Custo: **R$ 0,00**
- Velocidade: ~8-10s por requisição

### OPÇÃO 2: OpenAI (com custo)
1. Obtenha chave em: https://platform.openai.com/api/keys
2. Edite `.env`:
   ```
   OPENAI_API_KEY=sk-sua-chave
   ```
3. Reinicie servidor

---

## 📁 ARQUIVOS IMPORTANTES

| Arquivo | Uso |
|---------|-----|
| `run.py` | Inicia servidor |
| `.env` | Suas configurações (não commitar) |
| `requirements.txt` | Dependências |
| `README.md` | Documentação principal |
| `FALLBACK_LOCAL.md` | Como usar grátis |

---

## 🔧 COMANDOS ÚTEIS

```powershell
# Ativar venv
.\.venv\Scripts\Activate.ps1

# Instalar dependências
pip install -r requirements.txt

# Instalar fallback local
pip install transformers torch

# Rodar testes
pytest tests/

# Parar servidor
Ctrl+C
```

---

## 📖 DOCUMENTAÇÃO

Leia nesta ordem:
1. `README.md` - Setup e uso básico
2. `FALLBACK_LOCAL.md` - Se quiser usar grátis
3. `CHECKLIST.md` - Verificação completa

---

## ⚠️ ERROS COMUNS

| Erro | Solução |
|------|---------|
| `ModuleNotFoundError: app` | Certifique-se de estar em `C:\git\agente-noticias-ia` |
| `(.venv) não aparece` | Execute `.\.venv\Scripts\Activate.ps1` |
| Porta 8080 ocupada | Mude em `run.py` linha 8: `port=9000` |
| `ImportError: transformers` | Execute `pip install transformers torch` |

---

## 🎯 ENDPOINTS

| Endpoint | Método | O que faz |
|----------|--------|----------|
| `/health` | GET | Verifica se API está viva |
| `/llm-test` | POST | Gera manchete (JSON: `{"prompt":"..."}`) |
| `/docs` | GET | Documentação interativa (Swagger) |

---

## 💾 BACKUP RÁPIDO

Se precisar "resetar" o projeto:

```powershell
# Deletar arquivos gerados
del .env
del -r __pycache__
del -r tests/__pycache__
del -r app/__pycache__

# Reinstalar dependências
pip install --force-reinstall -r requirements.txt
pip install transformers torch
```

---

## 📞 SOS RÁPIDO

**Servidor não inicia?**
```powershell
python run.py --reload
# Se der erro, verifique venv e dependências
```

**Endpoint não responde?**
```powershell
# Verifique se servidor está rodando
# Acesse http://localhost:8080/health
# Deve retornar {"status": "ok"}
```

**Qual modelo local usar?**
- `distilgpt2` (padrão, rápido, ~500MB)
- `gpt2` (melhor qualidade, mais lento, ~500MB)
- `EleutherAI/gpt-neo-125M` (bom balanceamento, ~300MB)

---

## 🎓 ESTRUTURA DE PASTAS

```
C:\git\agente-noticias-ia\
├── run.py                 ← INICIE DAQUI
├── requirements.txt       ← Dependências
├── .env                   ← VOCÊ CRIA (chave OpenAI)
├── .env.example          ← COPIE DAQUI
├── README.md             ← LEIA ISTO
├── FALLBACK_LOCAL.md     ← LEIA ISTO
├── CHECKLIST.md          ← LEIA ISTO
├── QUICK_START.md        ← Este arquivo
├── app/
│   ├── main.py           ← Endpoints
│   ├── config.py         ← Variáveis
│   └── langchain_integration.py ← Geração
└── tests/
    ├── test_request.py
    └── test_local_generate.py
```

---

## ✅ CHECKLIST DE PRIMEIRO USO

- [ ] Ativar venv (`.\.venv\Scripts\Activate.ps1`)
- [ ] Iniciar servidor (`python run.py`)
- [ ] Testar health (`curl localhost:8080/health`)
- [ ] Testar llm-test (ver exemplo acima)
- [ ] Ler `README.md`
- [ ] (Opcional) Adicionar chave OpenAI no `.env`

---

## 🎉 VOCÊ ESTÁ PRONTO!

Qualquer dúvida, consulte a documentação completa:
- README.md
- FALLBACK_LOCAL.md
- CHECKLIST.md

**Aproveite! 🚀**

