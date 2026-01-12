from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from model_utils import process_objects 
import cv2
import numpy as np

# =========================
# App FastAPI
# =========================
app = FastAPI(title="EcoVision API")

# =========================
# CORS - Permite que o frontend local acesse a API
# =========================
origins = [
    "https://bonincompras.github.io/recyctech-front/",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# Endpoints
# =========================

# --- Health check ---
@app.get("/")
def health_check():
    return {"status": "API está rodando 🚀"}

# --- Analisar imagem (com IA) ---
@app.post("/analisar")
async def analisar_imagem(file: UploadFile = File(...)):
    try:
        # Salvar a imagem temporariamente
        img_data = await file.read()
        image = np.frombuffer(img_data, np.uint8)
        image = cv2.imdecode(image, cv2.IMREAD_COLOR)

        if image is None:
            raise ValueError("Não foi possível decodificar a imagem.")


        result = process_objects(image)

        return JSONResponse(content={"objetos": result})

    except Exception as e:

        print(f"Erro ao processar a imagem: {str(e)}")
        return JSONResponse(
            {"erro": f"Erro ao analisar a imagem: {str(e)}"},
            status_code=500
        )

# --- Salvar feedback (retorno simples) ---
@app.post("/feedback")
async def salvar_feedback(
    categoria: str = Form(...), 
    feedback: str = Form(...),   
):
    try:
        return {"status": "feedback salvo"}

    except Exception as e:
        return JSONResponse({"erro": str(e)}, status_code=500)
