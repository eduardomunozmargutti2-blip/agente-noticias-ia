"""
Debug script para testar OpenAI
Use: python debug_openai.py
Certifique-se que tem OPENAI_API_KEY no .env
"""

import logging
import sys

# Setup logging detalhado
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def main():
    logger.info("=" * 60)
    logger.info("🐛 DEBUGGING: Teste de OpenAI API")
    logger.info("=" * 60)

    try:
        # Teste 1: Verificar chave
        logger.debug("1️⃣ Verificando OpenAI API Key...")
        from app.config import OPENAI_API_KEY, OPENAI_MODEL

        if not OPENAI_API_KEY:
            logger.error("   ❌ OPENAI_API_KEY não está configurada!")
            logger.error("      1. Obtenha chave em: https://platform.openai.com/api/keys")
            logger.error("      2. Adicione ao arquivo .env:")
            logger.error("         OPENAI_API_KEY=sk-...")
            logger.error("      3. Tente novamente")
            return 1

        logger.info(f"   ✓ Chave configurada (primeiros 10 chars: {OPENAI_API_KEY[:10]}...)")
        logger.info(f"   ✓ Modelo: {OPENAI_MODEL}")

        # Teste 2: Importar cliente
        logger.debug("2️⃣ Importando cliente OpenAI...")
        from openai import OpenAI
        logger.info("   ✓ Cliente OpenAI importado")

        # Teste 3: Criar cliente
        logger.debug("3️⃣ Criando cliente OpenAI...")
        client = OpenAI(api_key=OPENAI_API_KEY)
        logger.info("   ✓ Cliente criado")

        # Teste 4: Fazer requisição
        logger.debug("4️⃣ Fazendo requisição a OpenAI...")

        prompt = "Escreva uma manchete curta sobre inteligência artificial"
        logger.info(f"   Prompt: {prompt}")
        logger.info(f"   Modelo: {OPENAI_MODEL}")

        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "Você é um jornalista experiente."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=60
        )

        result = response.choices[0].message.content.strip()
        logger.info(f"   ✓ OpenAI respondeu: {result}")

        logger.info("=" * 60)
        logger.info("✅ OpenAI está funcionando corretamente!")
        logger.info("=" * 60)
        return 0

    except KeyError as e:
        logger.error(f"❌ Chave não encontrada: {e}")
        logger.error("   Certifique-se que .env tem OPENAI_API_KEY=sk-...")
        return 1

    except Exception as e:
        logger.exception(f"❌ ERRO: {e}")
        logger.error("=" * 60)

        # Diagnóstico
        error_str = str(e).lower()
        if "insufficient_quota" in error_str or "quota" in error_str:
            logger.error("PROBLEMA: Sem saldo/quota no OpenAI")
            logger.error("SOLUÇÃO: Adicione crédito em https://platform.openai.com/account/billing/overview")
        elif "invalid_api_key" in error_str or "unauthorized" in error_str:
            logger.error("PROBLEMA: Chave API inválida")
            logger.error("SOLUÇÃO: Verifique a chave em https://platform.openai.com/api/keys")
        elif "connection" in error_str:
            logger.error("PROBLEMA: Erro de conexão com OpenAI")
            logger.error("SOLUÇÃO: Verifique sua internet e firewall")

        logger.error("=" * 60)
        return 1

if __name__ == '__main__':
    sys.exit(main())

