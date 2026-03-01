# 🔧 SOLUÇÃO: WinError 10013 - Problema de Porta/Firewall

Erro recebido:
```
ERROR: [WinError 10013] Foi feita uma tentativa de acesso a um soquete de uma maneira que é proibida pelas permissões de acesso
```

---

## 🎯 SOLUÇÃO RÁPIDA

### Opção 1: Use `localhost` ao invés de `0.0.0.0`
✅ **JÁ FEITO** - Arquivos atualizados:
- `run.py` - Agora usa `localhost`
- `debug_run.py` - Agora usa `localhost`

### Opção 2: Rodar assim (novo):
```powershell
cd C:\git\agente-noticias-ia
.\.venv\Scripts\Activate.ps1
python run.py
```

### Opção 3: Se ainda der erro, tente porta diferente:
```python
# Edite run.py e mude port=8080 para port=9000
uvicorn.run("app.main:app", host="localhost", port=9000, reload=False)
```

---

## 🐛 O que era o problema?

```
0.0.0.0 = "escuta em todas as interfaces de rede"
          ↓
        Precisa de permissão especial
        Pode ter problema com firewall
        
localhost = "apenas na máquina local"
         ↓
        Mais seguro
        Não precisa de permissão
        Melhor para debug
```

---

## ✅ O que foi corrigido

| Arquivo | Antes | Depois |
|---------|-------|--------|
| `run.py` | `host="0.0.0.0"` | `host="localhost"` ✅ |
| `debug_run.py` | `host="0.0.0.0"` | `host="localhost"` ✅ |

---

## 🚀 TESTE AGORA

```powershell
# Terminal 1:
python run.py

# Terminal 2 (após 2-3 segundos):
curl.exe http://localhost:8080/health

# Deve retornar:
# {"status":"ok"}
```

---

## 🆘 Se ainda não funcionar

### Passo 1: Execute diagnóstico
```powershell
python diagnose.py
```

### Passo 2: Verifique se porta está em uso
```powershell
netstat -ano | findstr ":8080"
```
Se retornar algo, tem processo em uso. Mude para porta 9000.

### Passo 3: Tente porta diferente
```python
# Em run.py ou debug_run.py:
uvicorn.run("app.main:app", host="localhost", port=9000, reload=False)
```

### Passo 4: Firewall Windows
Se tudo acima não funcionar, pode ser firewall:
1. Painel de Controle → Firewall do Windows
2. Clique em "Permitir um app"
3. Procure Python, marque as caixas
4. Clique "OK"

---

## 💡 DICA: Por que localhost é melhor

✅ **localhost** (recomendado):
- Só aceita conexões locais (sua máquina)
- Não precisa de permissão
- Mais seguro
- Ideal para desenvolvimento

❌ **0.0.0.0** (para produção):
- Aceita de qualquer lugar
- Precisa de permissão especial
- Requer firewall configurado
- Para servidores públicos

---

## 📝 Resumo das Mudanças

```
Arquivo: run.py
-    host="0.0.0.0"
+    host="localhost"

Arquivo: debug_run.py
-    host="0.0.0.0"
+    host="localhost"

Arquivo: diagnose.py (novo)
+    Script para diagnosticar problemas
```

---

## ✨ Próximas Ações

1. ✅ Arquivos já foram corrigidos
2. 👉 Execute: `python run.py`
3. 👉 Teste: `curl http://localhost:8080/health`
4. 👉 Se funcionar, você está pronto!

---

**Seu servidor deve estar funcionando agora! 🚀**

Se ainda tiver problema, execute:
```powershell
python diagnose.py
```

