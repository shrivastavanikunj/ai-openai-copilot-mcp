from fastapi import FastAPI
from app.api import copilot, ingest, qa

app = FastAPI(title="OpenAI Copilot MCP")

app.include_router(ingest.router, prefix="/ingest")
app.include_router(copilot.router, prefix="/copilot")
app.include_router(qa.router, prefix="/qa")
