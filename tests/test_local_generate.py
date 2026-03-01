from app.langchain_integration import _local_generate

if __name__ == '__main__':
    print('Gerando com modelo local...')
    print(_local_generate('inteligência artificial erica', max_tokens=20))

