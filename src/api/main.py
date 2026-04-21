from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(title="Storage Optimizer API")
app.include_router(router)

@app.get("/")
def health():
    return {"status": "ok"}