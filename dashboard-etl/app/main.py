# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import upload

app = FastAPI(
    title="Dashboard RH - Motor ETL",
    description="Serviço de Ingestão e Tratamento de Dados de RH",
    version="1.0.0"
)

# Configuração de CORS para permitir que o Frontend comunique com o ETL se necessário
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro das rotas
app.include_router(upload.router, prefix="/api/v1/etl", tags=["Ingestão de Arquivos"])

@app.get("/")
def health_check():
    return {"status": "online", "service": "ETL Motor", "version": "1.0.0"}