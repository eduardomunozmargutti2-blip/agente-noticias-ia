"""
Script de diagnóstico para identificar problemas com o servidor
"""

import sys
import socket
import subprocess

print("=" * 60)
print("🔍 DIAGNÓSTICO DO SERVIDOR FASTAPI")
print("=" * 60)

# Teste 1: Python
print("\n1️⃣ Verificando Python...")
print(f"   ✓ Versão: {sys.version}")
print(f"   ✓ Executável: {sys.executable}")

# Teste 2: Dependências
print("\n2️⃣ Verificando dependências...")
try:
    import fastapi
    print(f"   ✓ FastAPI: {fastapi.__version__}")
except ImportError as e:
    print(f"   ❌ FastAPI: {e}")

try:
    import uvicorn
    print(f"   ✓ Uvicorn: {uvicorn.__version__}")
except ImportError as e:
    print(f"   ❌ Uvicorn: {e}")

try:
    import openai
    print(f"   ✓ OpenAI: {openai.__version__}")
except ImportError as e:
    print(f"   ❌ OpenAI: {e}")

# Teste 3: Portas
print("\n3️⃣ Verificando portas...")
for port in [8080, 8081, 8082, 9000]:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', port))
    status = "EM USO" if result == 0 else "LIVRE"
    print(f"   Porta {port}: {status}")
    sock.close()

# Teste 4: App importável
print("\n4️⃣ Verificando aplicação...")
try:
    from app.main import app
    print("   ✓ app.main importado")
    print(f"   ✓ FastAPI app: {app.title}")
except Exception as e:
    print(f"   ❌ Erro ao importar: {e}")

# Teste 5: Config
print("\n5️⃣ Verificando configuração...")
try:
    from app.config import OPENAI_API_KEY, OPENAI_MODEL
    print(f"   ✓ OPENAI_MODEL: {OPENAI_MODEL}")
    if OPENAI_API_KEY:
        print(f"   ✓ OPENAI_API_KEY: Configurada")
    else:
        print(f"   ⚠️ OPENAI_API_KEY: Não configurada (usará fallback)")
except Exception as e:
    print(f"   ❌ Erro: {e}")

print("\n" + "=" * 60)
print("✅ DIAGNÓSTICO COMPLETO")
print("=" * 60)
print("\nSe tudo está OK acima, tente:")
print("  python run.py")
print("  ou")
print("  python debug_run.py")

