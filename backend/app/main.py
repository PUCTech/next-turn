from fastapi import FastAPI

app = FastAPI(
    title="Next Turn API",
    description="API do Next Turn",
    version="0.1.0",
)

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}