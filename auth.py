from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from security import verify_password, create_token, get_password_hash

router = APIRouter(tags=["Autenticación"])

# Usuario sin base de datos, es decir, sin persistencia
FAKE_USER_DB = {
    "admin": {
        "username": "admin",
        "hashed_password": get_password_hash("ChuckNorris2026") # contraseña 1234
    }
}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user_dict = FAKE_USER_DB.get(form_data.username)
    if not user_dict:
        raise HTTPException(status_code=400, detail="Usuario incorrecto")
    
    if not verify_password(form_data.password, user_dict["hashed_password"]):
        raise HTTPException(status_code=400, detail="Contraseña incorrecta")
    
    access_token = create_token(user_dict["username"])
    return {"access_token": access_token, "token_type": "bearer"}