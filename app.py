import os

from typing import Optional

from fastapi import FastAPI, HTTPException, Header, Depends

from fastapi.staticfiles import StaticFiles

from fastapi.responses import FileResponse

from pydantic import BaseModel

import uvicorn

from database import get_db, init_db, hash_password

from auth import create_session, delete_session, get_current_user

from routes_courses import router as courses_router

from routes_interactions import router as interactions_router

init_db()

app = FastAPI(

    title="EduSimple - Plateforme e-Learning Modulaire",

    description="Architecture simple et modulaire (FastAPI + SQLite + Gemini AI)",

)

STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")

os.makedirs(STATIC_DIR, exist_ok=True)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

class LoginRequest(BaseModel):

    email: str

    password: str

@app.get("/")

def index():

    return FileResponse(os.path.join(STATIC_DIR, "index.html"))

@app.post("/api/login")

def login(data: LoginRequest):

    conn = get_db()

    user = conn.execute(

        "SELECT id, nom, email, password_hash, role FROM users WHERE email = ?",

        (data.email.strip(),),

    ).fetchone()

    conn.close()

    if not user or user["password_hash"] != hash_password(data.password):

        raise HTTPException(status_code=401, detail="Email ou mot de passe incorrect")

    token = create_session(user["id"])

    return {

        "token": token,

        "user": {

            "id": user["id"],

            "nom": user["nom"],

            "email": user["email"],

            "role": user["role"],

        },

    }

@app.post("/api/logout")

def logout(authorization: Optional[str] = Header(None)):

    delete_session(authorization)

    return {"message": "Deconnecte"}

@app.get("/api/me")

def me(user=Depends(get_current_user)):

    return user

app.include_router(courses_router)

app.include_router(interactions_router)

if __name__ == "__main__":

    print("Demarrage de EduSimple (Modulaire + Gemini AI) sur http://127.0.0.1:8001 ...")

    uvicorn.run(app, host="127.0.0.1", port=8001)
