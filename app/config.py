import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
OPENAI_MODEL = os.environ.get("OPENAI_MODEL", "gpt-3.5-turbo")
# Model name used for local fallback (Hugging Face). Defaults to a small CPU-friendly model.
LOCAL_MODEL = os.environ.get("LOCAL_MODEL", "distilgpt2")

if not OPENAI_API_KEY:
    # Do not raise here; allow app to start but endpoints will error if key missing
    pass
