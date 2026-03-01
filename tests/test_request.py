import requests
import os

# Simple test script that calls the running server on localhost:8080

def test_llm():
    url = os.environ.get("TEST_URL", "http://localhost:8080/llm-test")
    payload = {"prompt": "Escreva uma manchete curta sobre inteligência artificial"}
    resp = requests.post(url, json=payload, timeout=10)
    print(resp.status_code)
    print(resp.text)


if __name__ == "__main__":
    test_llm()

