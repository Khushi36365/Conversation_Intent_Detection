from fastapi import FastAPI
from app.routes.intent_routes import router

app = FastAPI(
    title="AI Conversational Intent Detection",
    version="1.0.0"
)

app.include_router(router)