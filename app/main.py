from fastapi import FastAPI
from .routers import health
from .db import Base, engine

# Crea tablas si no existen (para el ejemplo)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI on Fly.io with Supabase")

# Rutas
app.include_router(health.router)

@app.get("/")
def root():
    return {"message": "API funcionando 🚀", "docs": "/docs"}
