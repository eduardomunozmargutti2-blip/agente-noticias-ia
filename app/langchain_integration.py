from openai import OpenAI
from .config import OPENAI_API_KEY, OPENAI_MODEL, LOCAL_MODEL


def make_client():
    """Create OpenAI client from API key."""
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY is not set. Create a .env with your key.")
    return OpenAI(api_key=OPENAI_API_KEY)


def _local_generate(prompt: str, max_tokens: int = 60, model_name: str = None) -> str:
    """Local CPU fallback using Hugging Face transformers.

    This uses a small model (default: distilgpt2) that can run on CPU. It's slower
    and less capable than OpenAI, but it does not incur costs.

    To enable this fallback install the optional dependencies:
      pip install transformers torch

    On Windows, pip will install CPU-only torch builds by default for most Python versions.
    """
    try:
        from transformers import pipeline
    except Exception as e:  # ImportError or other
        raise RuntimeError(
            "Local fallback requires the 'transformers' package. Install it with: pip install transformers torch"
        ) from e

    # Determine model to use
    model_to_use = model_name or LOCAL_MODEL or "distilgpt2"

    # Create a better prompt in Portuguese that encourages coherent output
    # Use a more structured prompt to guide the model
    template = f"Responda em portugues: {prompt}"

    gen = pipeline("text-generation", model=model_to_use, device=-1)

    # Generate with better parameters
    try:
        out = gen(
            template,
            max_new_tokens=max_tokens,
            do_sample=True,
            temperature=0.5,  # Lower temperature for more coherent output
            top_p=0.9,
            num_return_sequences=1
        )
        text = out[0]["generated_text"]
    except Exception as e:
        # If generation fails, return a simple fallback
        return f"Falha ao responder: {prompt[:50]}"

    # Try to extract a single line answer after the prompt
    # Remove the original template if the model echoed it
    if text.startswith(template):
        text = text[len(template):].strip()

    # Take the first line only
    first_line = text.splitlines()[0].strip() if text else ""

    # If result is empty or too short, return a generic response
    if not first_line or len(first_line) < 5:
        return f"Resumo: {prompt[:50]}..."

    # Fallback to the whole text if no newline
    return first_line or text.strip()


def generate_short_headline(prompt: str, max_tokens: int = 60) -> str:
    """Generate a short news-style headline from a prompt.

    Strategy:
    1. Try OpenAI API (if key present).
    2. On quota errors (429 / insufficient_quota) or other failures, fall back
       to a small local model via Hugging Face transformers (if installed).

    This makes the integration usable mesmo quando você estiver sem tokens,
    desde que aceite o desempenho e qualidade inferiores do modelo local.
    """
    # Prefer OpenAI when configured
    if OPENAI_API_KEY:
        try:
            client = make_client()
            # Better prompt in Portuguese
            template = f"Gere uma manchete jornalística curta (máx 10 palavras) sobre: {prompt}"

            response = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "Você é um jornalista experiente. Crie manchetes curtas, claras e em português brasileiro."
                    },
                    {"role": "user", "content": template}
                ],
                temperature=0.7,
                max_tokens=max_tokens
            )

            return response.choices[0].message.content.strip()
        except Exception as e:
            # If it's clearly a quota/429 error, try local fallback; otherwise re-raise
            msg = str(e).lower()
            if "insufficient_quota" in msg or "quota" in msg or "429" in msg:
                try:
                    return _local_generate(prompt, max_tokens=max_tokens)
                except Exception as local_e:
                    # Provide both errors for easier debugging
                    raise RuntimeError(
                        f"OpenAI failed ({e}) and local fallback failed ({local_e})."
                    ) from local_e
            # For other errors, re-raise to surface details
            raise
    else:
        # No API key: try local generation
        return _local_generate(prompt, max_tokens=max_tokens)
