"""Entry point to run the FastAPI app on port 8080.
Run with: python run.py
"""
import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="localhost", port=8080, reload=False)

