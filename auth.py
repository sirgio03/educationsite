import secrets

from typing import Optional

from fastapi import Header, HTTPException, Depends

from database import get_db

SESSIONS = {}

def create_session(user_id: int) -> str:

    token = secrets.token_hex(16)

    SESSIONS[token] = user_id

    return token

def delete_session(authorization: Optional[str]):

    if authorization and authorization.startswith("Bearer "):

        token = authorization.replace("Bearer ", "").strip()

        SESSIONS.pop(token, None)

def get_current_user(authorization: Optional[str] = Header(None)):

    if not authorization or not authorization.startswith("Bearer "):

        raise HTTPException(status_code=401, detail="Non authentifie")

    token = authorization.replace("Bearer ", "").strip()

    user_id = SESSIONS.get(token)

    if not user_id:

        raise HTTPException(status_code=401, detail="Session expiree ou invalide")

    conn = get_db()

    user = conn.execute(

        "SELECT id, nom, email, role FROM users WHERE id = ?", (user_id,)

    ).fetchone()

    conn.close()

    if not user:

        raise HTTPException(status_code=401, detail="Utilisateur introuvable")

    return dict(user)

def require_roles(allowed_roles):

    def checker(user=Depends(get_current_user)):

        if user["role"] not in allowed_roles:

            raise HTTPException(

                status_code=403,

                detail=f"Acces refuse. Role requis : {', '.join(allowed_roles)}",

            )

        return user

    return checker
