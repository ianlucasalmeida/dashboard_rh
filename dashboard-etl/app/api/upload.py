# app/api/upload.py
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.processor import process_workforce_csv

router = APIRouter()

@router.post("/upload/workforce")
async def upload_workforce_data(file: UploadFile = File(...)):
    """
    Endpoint para upload de planilhas CSV/Excel da base de Workforce.
    """
    # Validação simples de extensão
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Apenas arquivos CSV são permitidos neste endpoint.")
    
    # Lê o arquivo em bytes
    conteudo = await file.read()
    
    # Chama a camada de serviço (regras de negócio e ETL)
    resultado = process_workforce_csv(conteudo, file.filename)
    
    if resultado["status"] == "erro":
        raise HTTPException(status_code=500, detail=f"Erro no processamento ETL: {resultado['mensagem']}")
        
    return resultado