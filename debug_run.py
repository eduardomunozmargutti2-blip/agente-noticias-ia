"""
Debug entry point com hot-reload habilitado.

Use: python debug_run.py

Características:
- Hot-reload: Recarrega quando arquivo mudar
- Log level DEBUG: Mostra mais informações
- Breakpoints funcionam normalmente
"""

import uvicorn
import sys

if __name__ == "__main__":
    try:
        print("🚀 Iniciando servidor com debug...")
        print("🌐 Acesse: http://localhost:8080")
        print("📚 Docs: http://localhost:8080/docs")
        print("⏹️ Pressione Ctrl+C para parar\n")

        uvicorn.run(
            "app.main:app",
            host="localhost",      # Use localhost para evitar firewall
            port=8080,
            reload=True,           # 🔄 Hot-reload habilitado
            log_level="info",      # 📊 Mostra logs
            reload_dirs=["app"],   # 📁 Recarrega quando app/ mudar
            access_log=True,
        )
    except OSError as e:
        print(f"❌ ERRO: {e}")
        print("\n💡 SOLUÇÕES:")
        print("   1. Feche qualquer outro processo na porta 8080")
        print("   2. Tente usar run.py em vez de debug_run.py")
        print("   3. Reinicie o terminal/PyCharm")
        print("   4. Se problema persistir, use: python diagnose.py")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n⏹️ Servidor parado")
        sys.exit(0)


