"""
Debug script para testar a geração local (fallback)
Use: python debug_transformers.py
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
    logger.info("🐛 DEBUGGING: Teste de Fallback Local (Transformers)")
    logger.info("=" * 60)

    try:
        # Teste 1: Importar config
        logger.debug("1️⃣ Importando config...")
        from app.config import LOCAL_MODEL, OPENAI_API_KEY
        logger.info(f"   ✓ Modelo local: {LOCAL_MODEL}")
        logger.info(f"   ✓ OpenAI key: {'Configurada' if OPENAI_API_KEY else 'NÃO configurada'}")

        # Teste 2: Importar função
        logger.debug("2️⃣ Importando função _local_generate...")
        from app.langchain_integration import _local_generate
        logger.info("   ✓ Função importada")

        # Teste 3: Verificar transformers
        logger.debug("3️⃣ Verificando transformers...")
        try:
            import transformers
            logger.info(f"   ✓ transformers {transformers.__version__}")
        except ImportError:
            logger.error("   ❌ transformers não instalado!")
            logger.error("      Execute: pip install transformers torch")
            return 1

        # Teste 4: Gerar manchete
        logger.debug("4️⃣ Gerando manchete...")
        prompt = "Escreva uma manchete sobre inteligência artificial"
        logger.info(f"   Prompt: {prompt}")

        result = _local_generate(prompt, max_tokens=20)
        logger.info(f"   ✓ Resultado: {result}")

        logger.info("=" * 60)
        logger.info("✅ TUDO OK! Fallback local está funcionando!")
        logger.info("=" * 60)
        return 0

    except Exception as e:
        logger.exception(f"❌ ERRO: {e}")
        logger.error("=" * 60)
        logger.error("Dicas de solução:")
        logger.error("1. Certifique-se que venv está ativado")
        logger.error("2. Execute: pip install transformers torch")
        logger.error("3. Tente novamente")
        logger.error("=" * 60)
        return 1

if __name__ == '__main__':
    sys.exit(main())

