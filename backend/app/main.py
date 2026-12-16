from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import games

app = FastAPI(
    title="Next Turn API",
    description="API do Next Turn",
    version="0.1.0",
)

app.include_router(games.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["GET"],
)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}

