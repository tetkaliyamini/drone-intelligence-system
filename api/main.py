from fastapi import FastAPI
from api.routes import chat, calculate

app = FastAPI(
    title="Drone Intelligence System",
    description="AI-powered drone intelligence platform for India",
    version="1.0"
)

app.include_router(chat.router)
app.include_router(calculate.router)

@app.get("/")
def root():
    return {"message": "Drone Intelligence System API is running"}
