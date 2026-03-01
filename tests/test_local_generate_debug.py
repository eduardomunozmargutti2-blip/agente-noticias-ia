import traceback
import importlib

try:
    from app.langchain_integration import _local_generate
    print('transformers available?')
    try:
        tfm = importlib.import_module('transformers')
        print('transformers version:', getattr(tfm, '__version__', 'unknown'))
    except Exception as ie:
        print('could not import transformers:', ie)

    print('Starting generation...')
    out = _local_generate('inteligência artificial erica', max_tokens=20)
    print('OUTPUT:', out)
except Exception as e:
    print('EXCEPTION:')
    traceback.print_exc()

