from typing import Optional, List, Dict

from fastapi import APIRouter, HTTPException, Depends

from pydantic import BaseModel

from database import get_db

from auth import get_current_user, require_roles

from ai_tutor import ask_tutor, generate_assignment_tips

router = APIRouter(prefix="/api", tags=["Devoirs, Forum, Etudiants, Admin & Assistant"])

class AssignmentCreate(BaseModel):

    course_id: int

    titre: str

    description: str

    date_limite: str

class SubmissionCreate(BaseModel):

    contenu: str

class TipsRequest(BaseModel):

    draft: Optional[str] = ""

class GradeRequest(BaseModel):

    note: float

    commentaire: str

class MessageCreate(BaseModel):

    course_id: int

    question: str

class ReplyRequest(BaseModel):

    reponse_prof: str

class StudentCreate(BaseModel):

    nom: str

    email: str

    password: str = "123456"

    course_id: Optional[int] = None

class ChatRequest(BaseModel):

    message: str

    course_context: Optional[str] = None

    history: Optional[List[Dict[str, str]]] = None

@router.get("/assignments")

def list_assignments(user=Depends(get_current_user)):

    conn = get_db()

    rows = conn.execute("""
        SELECT a.*, c.code AS course_code, c.titre AS course_titre,
               (SELECT COUNT(*) FROM submissions s WHERE s.assignment_id = a.id) AS nb_soumissions
        FROM assignments a
        JOIN courses c ON c.id = a.course_id
        ORDER BY a.id DESC
    """).fetchall()

    result = []

    for r in rows:

        item = dict(r)

        if user["role"] == "etudiant":

            sub = conn.execute(

                "SELECT * FROM submissions WHERE assignment_id = ? AND student_id = ?",

                (r["id"], user["id"]),

            ).fetchone()

            item["ma_soumission"] = dict(sub) if sub else None

        result.append(item)

    conn.close()

    return result

@router.post("/assignments")

def create_assignment(

    data: AssignmentCreate, user=Depends(require_roles(["enseignant", "admin"]))

):

    conn = get_db()

    conn.execute(

        "INSERT INTO assignments (course_id, titre, description, date_limite) VALUES (?, ?, ?, ?)",

        (data.course_id, data.titre.strip(), data.description.strip(), data.date_limite),

    )

    conn.commit()

    conn.close()

    return {"message": "Devoir cree avec succes"}

@router.post("/assignments/{assignment_id}/submit")

def submit_assignment(

    assignment_id: int,

    data: SubmissionCreate,

    user=Depends(require_roles(["etudiant"])),

):

    conn = get_db()

    existing = conn.execute(

        "SELECT id FROM submissions WHERE assignment_id = ? AND student_id = ?",

        (assignment_id, user["id"]),

    ).fetchone()

    if existing:

        conn.execute(

            "UPDATE submissions SET contenu = ?, date_depot = CURRENT_TIMESTAMP WHERE id = ?",

            (data.contenu.strip(), existing["id"]),

        )

    else:

        conn.execute(

            "INSERT INTO submissions (assignment_id, student_id, contenu) VALUES (?, ?, ?)",

            (assignment_id, user["id"], data.contenu.strip()),

        )

    conn.commit()

    conn.close()

    return {"message": "Devoir depose avec succes"}

@router.post("/assignments/{assignment_id}/tips")

def get_assignment_tips(

    assignment_id: int,

    data: TipsRequest,

    user=Depends(require_roles(["etudiant"])),

):

    conn = get_db()

    assignment = conn.execute(

        "SELECT titre, description FROM assignments WHERE id = ?", (assignment_id,)

    ).fetchone()

    conn.close()

    if not assignment:

        raise HTTPException(status_code=404, detail="Devoir introuvable")

    tips = generate_assignment_tips(

        assignment["titre"], assignment["description"], data.draft or ""

    )

    return {"tips": tips}

@router.get("/assignments/{assignment_id}/submissions")

def get_submissions(

    assignment_id: int, user=Depends(require_roles(["enseignant", "admin"]))

):

    conn = get_db()

    rows = conn.execute(

        """SELECT s.*, u.nom AS etudiant_nom, u.email AS etudiant_email
           FROM submissions s
           JOIN users u ON u.id = s.student_id
           WHERE s.assignment_id = ?
           ORDER BY s.date_depot DESC""",

        (assignment_id,),

    ).fetchall()

    conn.close()

    return [dict(r) for r in rows]

@router.post("/submissions/{submission_id}/grade")

def grade_submission(

    submission_id: int,

    data: GradeRequest,

    user=Depends(require_roles(["enseignant", "admin"])),

):

    if data.note < 0 or data.note > 20:

        raise HTTPException(status_code=400, detail="La note doit etre entre 0 et 20")

    conn = get_db()

    conn.execute(

        "UPDATE submissions SET note = ?, commentaire = ? WHERE id = ?",

        (data.note, data.commentaire.strip(), submission_id),

    )

    conn.commit()

    conn.close()

    return {"message": "Note enregistree"}

@router.get("/messages")

def list_messages(user=Depends(get_current_user)):

    conn = get_db()

    rows = conn.execute("""
        SELECT m.*, u.nom AS auteur_nom, c.code AS course_code, c.titre AS course_titre
        FROM messages m
        JOIN users u ON u.id = m.author_id
        JOIN courses c ON c.id = m.course_id
        ORDER BY m.id DESC
    """).fetchall()

    conn.close()

    return [dict(r) for r in rows]

@router.post("/messages")

def create_message(data: MessageCreate, user=Depends(require_roles(["etudiant"]))):

    conn = get_db()

    conn.execute(

        "INSERT INTO messages (course_id, author_id, question) VALUES (?, ?, ?)",

        (data.course_id, user["id"], data.question.strip()),

    )

    conn.commit()

    conn.close()

    return {"message": "Question publiee"}

@router.post("/messages/{message_id}/reply")

def reply_message(

    message_id: int,

    data: ReplyRequest,

    user=Depends(require_roles(["enseignant", "admin"])),

):

    conn = get_db()

    conn.execute(

        "UPDATE messages SET reponse_prof = ? WHERE id = ?",

        (data.reponse_prof.strip(), message_id),

    )

    conn.commit()

    conn.close()

    return {"message": "Reponse enregistree"}

@router.get("/students")

def list_students(user=Depends(require_roles(["enseignant", "admin"]))):

    conn = get_db()

    rows = conn.execute("""
        SELECT u.id, u.nom, u.email,
               (SELECT COUNT(*) FROM enrollments e WHERE e.student_id = u.id) AS nb_cours,
               (SELECT ROUND(AVG(e.progression), 0) FROM enrollments e WHERE e.student_id = u.id) AS prog_moyenne,
               (SELECT ROUND(AVG(s.note), 2) FROM submissions s WHERE s.student_id = u.id AND s.note IS NOT NULL) AS note_moyenne
        FROM users u
        WHERE u.role = 'etudiant'
        ORDER BY u.nom ASC
    """).fetchall()

    conn.close()

    return [dict(r) for r in rows]

@router.post("/students")

def add_student(data: StudentCreate, user=Depends(require_roles(["enseignant", "admin"]))):

    conn = get_db()

    try:

        cur = conn.execute(

            "INSERT INTO users (nom, email, password_hash, role) VALUES (?, ?, ?, 'etudiant')",

            (data.nom.strip(), data.email.strip(), __import__("database").hash_password(data.password)),

        )

        student_id = cur.lastrowid

        if data.course_id:

            conn.execute(

                "INSERT OR IGNORE INTO enrollments (student_id, course_id, progression) VALUES (?, ?, 0)",

                (student_id, data.course_id),

            )

        conn.commit()

    except Exception:

        conn.close()

        raise HTTPException(status_code=400, detail="Cet email est deja utilise")

    conn.close()

    return {"id": student_id, "message": "Etudiant ajoute avec succes"}

@router.get("/admin/stats")

def admin_stats(user=Depends(require_roles(["admin"]))):

    conn = get_db()

    stats = {

        "nb_etudiants": conn.execute("SELECT COUNT(*) FROM users WHERE role='etudiant'").fetchone()[0],

        "nb_enseignants": conn.execute("SELECT COUNT(*) FROM users WHERE role='enseignant'").fetchone()[0],

        "nb_cours": conn.execute("SELECT COUNT(*) FROM courses").fetchone()[0],

        "nb_lecons": conn.execute("SELECT COUNT(*) FROM lessons").fetchone()[0],

        "nb_devoirs": conn.execute("SELECT COUNT(*) FROM assignments").fetchone()[0],

        "nb_messages": conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0],

        "utilisateurs": [

            dict(r)

            for r in conn.execute("SELECT id, nom, email, role FROM users ORDER BY id ASC").fetchall()

        ],

    }

    conn.close()

    return stats

@router.post("/chat")

def chat_with_tutor(data: ChatRequest, user=Depends(get_current_user)):

    if not data.message.strip():

        raise HTTPException(status_code=400, detail="Le message ne peut pas etre vide")

    return ask_tutor(

        message=data.message,

        user_role=user["role"],

        course_context=data.course_context,

        history=data.history,

    )
