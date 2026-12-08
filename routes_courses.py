from typing import Optional

from fastapi import APIRouter, HTTPException, Depends

from pydantic import BaseModel

from database import get_db

from auth import get_current_user, require_roles

from ai_tutor import (

    generate_course_with_lessons,

    generate_lesson_and_quiz,

    generate_quiz_feedback,

)

router = APIRouter(prefix="/api", tags=["Cours & Suivi"])

class CourseCreate(BaseModel):

    code: str

    titre: str

    description: str

class GenerateTopicRequest(BaseModel):

    topic: str

class LessonCreate(BaseModel):

    titre: str

    contenu: str

    quiz_question: Optional[str] = None

    quiz_opt_a: Optional[str] = None

    quiz_opt_b: Optional[str] = None

    quiz_opt_c: Optional[str] = None

    quiz_correct: Optional[str] = "A"

class QuizSubmit(BaseModel):

    reponse: str

@router.get("/courses")

def list_courses(user=Depends(get_current_user)):

    conn = get_db()

    rows = conn.execute("""
        SELECT c.*, u.nom AS prof_nom,
               (SELECT COUNT(*) FROM lessons l WHERE l.course_id = c.id) AS nb_lecons,
               (SELECT COUNT(*) FROM enrollments e WHERE e.course_id = c.id) AS nb_etudiants
        FROM courses c
        JOIN users u ON u.id = c.teacher_id
        ORDER BY c.id ASC
    """).fetchall()

    courses = []

    for r in rows:

        item = dict(r)

        if user["role"] == "etudiant":

            enr = conn.execute(

                "SELECT progression FROM enrollments WHERE student_id = ? AND course_id = ?",

                (user["id"], r["id"]),

            ).fetchone()

            item["inscrit"] = enr is not None

            item["progression"] = enr["progression"] if enr else 0

        else:

            item["inscrit"] = False

            item["progression"] = None

        courses.append(item)

    conn.close()

    return courses

@router.post("/courses")

def create_course(data: CourseCreate, user=Depends(require_roles(["enseignant", "admin"]))):

    conn = get_db()

    try:

        cur = conn.execute(

            "INSERT INTO courses (code, titre, description, teacher_id) VALUES (?, ?, ?, ?)",

            (data.code.strip().upper(), data.titre.strip(), data.description.strip(), user["id"]),

        )

        conn.commit()

        course_id = cur.lastrowid

    except Exception:

        conn.close()

        raise HTTPException(status_code=400, detail="Ce code de cours existe deja")

    conn.close()

    return {"id": course_id, "message": "Cours cree avec succes"}

@router.post("/courses/generate")

def generate_course(

    data: GenerateTopicRequest, user=Depends(require_roles(["enseignant", "admin"]))

):

    topic = data.topic.strip()

    if not topic:

        raise HTTPException(status_code=400, detail="Veuillez indiquer un sujet")

    generated = generate_course_with_lessons(topic)

    base_code = (generated.get("code") or "MOD-01").upper()[:12]

    conn = get_db()

    code = base_code

    suffix = 1

    while conn.execute("SELECT id FROM courses WHERE code = ?", (code,)).fetchone():

        code = f"{base_code[:8]}-{suffix}"

        suffix += 1

    cur = conn.execute(

        "INSERT INTO courses (code, titre, description, teacher_id) VALUES (?, ?, ?, ?)",

        (code, generated["titre"], generated["description"], user["id"]),

    )

    course_id = cur.lastrowid

    for l in generated.get("lessons", []):

        conn.execute(

            """INSERT INTO lessons
               (course_id, titre, contenu, quiz_question, quiz_opt_a, quiz_opt_b, quiz_opt_c, quiz_correct)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",

            (

                course_id,

                l.get("titre", "Chapitre"),

                l.get("contenu", ""),

                l.get("quiz_question"),

                l.get("quiz_opt_a"),

                l.get("quiz_opt_b"),

                l.get("quiz_opt_c"),

                (l.get("quiz_correct") or "A").upper()[:1],

            ),

        )

    conn.commit()

    conn.close()

    return {

        "id": course_id,

        "code": code,

        "titre": generated["titre"],

        "message": f"Cours '{generated['titre']}' genere avec {len(generated.get('lessons', []))} lecon(s) et quiz !",

    }

@router.post("/courses/{course_id}/enroll")

def enroll_course(course_id: int, user=Depends(require_roles(["etudiant"]))):

    conn = get_db()

    course = conn.execute("SELECT id FROM courses WHERE id = ?", (course_id,)).fetchone()

    if not course:

        conn.close()

        raise HTTPException(status_code=404, detail="Cours introuvable")

    conn.execute(

        "INSERT OR IGNORE INTO enrollments (student_id, course_id, progression) VALUES (?, ?, 0)",

        (user["id"], course_id),

    )

    conn.commit()

    conn.close()

    return {"message": "Inscription confirmee"}

@router.get("/courses/{course_id}/lessons")

def list_lessons(course_id: int, user=Depends(get_current_user)):

    conn = get_db()

    lessons = conn.execute(

        "SELECT * FROM lessons WHERE course_id = ? ORDER BY id ASC", (course_id,)

    ).fetchall()

    result = []

    for l in lessons:

        item = dict(l)

        if user["role"] == "etudiant":

            qr = conn.execute(

                "SELECT score, reussi FROM quiz_results WHERE student_id = ? AND lesson_id = ? ORDER BY id DESC LIMIT 1",

                (user["id"], l["id"]),

            ).fetchone()

            item["quiz_reussi"] = bool(qr["reussi"]) if qr else False

            item["dernier_score"] = qr["score"] if qr else None

            item.pop("quiz_correct", None)

        result.append(item)

    conn.close()

    return result

@router.post("/courses/{course_id}/lessons")

def create_lesson(

    course_id: int,

    data: LessonCreate,

    user=Depends(require_roles(["enseignant", "admin"])),

):

    conn = get_db()

    conn.execute(

        """INSERT INTO lessons
           (course_id, titre, contenu, quiz_question, quiz_opt_a, quiz_opt_b, quiz_opt_c, quiz_correct)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",

        (

            course_id,

            data.titre.strip(),

            data.contenu.strip(),

            data.quiz_question,

            data.quiz_opt_a,

            data.quiz_opt_b,

            data.quiz_opt_c,

            data.quiz_correct,

        ),

    )

    conn.commit()

    conn.close()

    return {"message": "Lecon ajoutee avec succes"}

@router.post("/courses/{course_id}/lessons/generate")

def generate_lesson(

    course_id: int,

    data: GenerateTopicRequest,

    user=Depends(require_roles(["enseignant", "admin"])),

):

    topic = data.topic.strip()

    if not topic:

        raise HTTPException(status_code=400, detail="Veuillez indiquer un sujet de chapitre")

    conn = get_db()

    course = conn.execute("SELECT titre FROM courses WHERE id = ?", (course_id,)).fetchone()

    if not course:

        conn.close()

        raise HTTPException(status_code=404, detail="Cours introuvable")

    l = generate_lesson_and_quiz(course["titre"], topic)

    conn.execute(

        """INSERT INTO lessons
           (course_id, titre, contenu, quiz_question, quiz_opt_a, quiz_opt_b, quiz_opt_c, quiz_correct)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",

        (

            course_id,

            l.get("titre", topic),

            l.get("contenu", ""),

            l.get("quiz_question"),

            l.get("quiz_opt_a"),

            l.get("quiz_opt_b"),

            l.get("quiz_opt_c"),

            (l.get("quiz_correct") or "A").upper()[:1],

        ),

    )

    conn.commit()

    conn.close()

    return {"message": f"Lecon '{l.get('titre', topic)}' et son quiz generes avec succes !"}

@router.post("/lessons/{lesson_id}/quiz")

def submit_quiz(

    lesson_id: int,

    data: QuizSubmit,

    user=Depends(require_roles(["etudiant"])),

):

    conn = get_db()

    lesson = conn.execute("SELECT * FROM lessons WHERE id = ?", (lesson_id,)).fetchone()

    if not lesson:

        conn.close()

        raise HTTPException(status_code=404, detail="Lecon introuvable")

    correct_letter = (lesson["quiz_correct"] or "A").upper()

    chosen_letter = data.reponse.upper()

    reussi = 1 if chosen_letter == correct_letter else 0

    score = 100 if reussi else 0

    conn.execute(

        "INSERT INTO quiz_results (student_id, lesson_id, score, reussi) VALUES (?, ?, ?, ?)",

        (user["id"], lesson_id, score, reussi),

    )

    course_id = lesson["course_id"]

    conn.execute(

        "INSERT OR IGNORE INTO enrollments (student_id, course_id, progression) VALUES (?, ?, 0)",

        (user["id"], course_id),

    )

    total_lessons = conn.execute(

        "SELECT COUNT(*) FROM lessons WHERE course_id = ?", (course_id,)

    ).fetchone()[0]

    passed_lessons = conn.execute(

        """SELECT COUNT(DISTINCT qr.lesson_id)
           FROM quiz_results qr
           JOIN lessons l ON l.id = qr.lesson_id
           WHERE qr.student_id = ? AND l.course_id = ? AND qr.reussi = 1""",

        (user["id"], course_id),

    ).fetchone()[0]

    progression = int((passed_lessons / total_lessons) * 100) if total_lessons > 0 else 0

    conn.execute(

        "UPDATE enrollments SET progression = ? WHERE student_id = ? AND course_id = ?",

        (progression, user["id"], course_id),

    )

    conn.commit()

    conn.close()

    opt_map = {

        "A": lesson["quiz_opt_a"] or "Option A",

        "B": lesson["quiz_opt_b"] or "Option B",

        "C": lesson["quiz_opt_c"] or "Option C",

    }

    feedback = generate_quiz_feedback(

        lesson_title=lesson["titre"],

        question=lesson["quiz_question"] or "",

        chosen_text=opt_map.get(chosen_letter, chosen_letter),

        correct_text=opt_map.get(correct_letter, correct_letter),

        is_correct=bool(reussi),

    )

    return {

        "reussi": bool(reussi),

        "score": score,

        "progression": progression,

        "bonne_reponse": correct_letter,

        "feedback": feedback,

    }

@router.get("/progress")

def get_progress(user=Depends(get_current_user)):

    conn = get_db()

    if user["role"] == "etudiant":

        rows = conn.execute("""
            SELECT c.code, c.titre, e.progression,
                   (SELECT COUNT(*) FROM quiz_results qr
                    JOIN lessons l ON l.id = qr.lesson_id
                    WHERE qr.student_id = e.student_id AND l.course_id = c.id AND qr.reussi = 1) AS quiz_reussis
            FROM enrollments e
            JOIN courses c ON c.id = e.course_id
            WHERE e.student_id = ?
        """, (user["id"],)).fetchall()

    else:

        rows = conn.execute("""
            SELECT u.nom AS etudiant_nom, c.code, c.titre, e.progression
            FROM enrollments e
            JOIN users u ON u.id = e.student_id
            JOIN courses c ON c.id = e.course_id
            ORDER BY u.nom ASC
        """).fetchall()

    conn.close()

    return [dict(r) for r in rows]
