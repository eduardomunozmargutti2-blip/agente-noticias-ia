#!/usr/bin/env python
"""Quick test para verificar se local fallback funciona."""

if __name__ == '__main__':
    print('=== Test 1: Verificar transformers ===')
    try:
        import transformers
        print(f'✓ transformers importado: {transformers.__version__}')
    except ImportError as e:
        print(f'✗ transformers não encontrado: {e}')
        exit(1)

    print('\n=== Test 2: Verificar torch ===')
    try:
        import torch
        print(f'✓ torch importado: {torch.__version__}')
    except ImportError as e:
        print(f'✗ torch não encontrado: {e}')
        exit(1)

    print('\n=== Test 3: Carregar pipeline (pode demorar) ===')
    try:
        from transformers import pipeline
        gen = pipeline('text-generation', model='distilgpt2', device=-1)
        print('✓ Pipeline carregado')
    except Exception as e:
        print(f'✗ Erro ao carregar pipeline: {e}')
        exit(1)

    print('\n=== Test 4: Gerar texto ===')
    try:
        prompt = 'Escreva uma manchete curta (1 linha) sobre: tecnologia'
        result = gen(prompt, max_new_tokens=20, do_sample=True, temperature=0.7)
        text = result[0]['generated_text']
        print(f'✓ Gerado: {text[:100]}...')
    except Exception as e:
        print(f'✗ Erro ao gerar: {e}')
        exit(1)

    print('\n=== TUDO OK! ===')

