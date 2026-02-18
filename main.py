from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel, Field

# Importaciones locales
from db import get_db, Base, engine
from models import Incidencia
from auth import router as auth_router
from deps import get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Incidencias",
    description="API para gestión de soporte técnico con JWT y MySQL",
    version="1.0.0"
)

app.include_router(auth_router)

# Esquemas Pydantic
class IncidenciaBase(BaseModel):
    titulo: str
    descripcion: str
    prioridad: str
    estado: str

class IncidenciaCreate(IncidenciaBase):
    pass

class IncidenciaResponse(IncidenciaBase):
    id: int
    class Config:
        from_attributes = True

# Endpoints

@app.get("/")
def root():
    return {"mensaje": "API funcionando. Ve a /docs"}

# GET /incidencias (Público - Lista desde MySQL)
@app.get("/incidencias", response_model=List[IncidenciaResponse], tags=["Incidencias"])
def leer_incidencias(db: Session = Depends(get_db)):
    return db.query(Incidencia).all()

# POST /incidencias (Protegido con JWT)
@app.post("/incidencias", response_model=IncidenciaResponse, tags=["Incidencias"])
def crear_incidencia(
    incidencia: IncidenciaCreate, 
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    nueva_incidencia = Incidencia(**incidencia.dict())
    db.add(nueva_incidencia)
    db.commit()
    db.refresh(nueva_incidencia)
    return nueva_incidencia

# Endpoint protegido extra (demostrar lectura de token)
@app.get("/users/me", tags=["Seguridad"])
def read_users_me(current_user: str = Depends(get_current_user)):
    return {"usuario_autenticado": current_user, "rol": "administrador"}