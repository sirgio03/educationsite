from fastapi.testclient import TestClient

from app import app

client = TestClient(app)

def login_as(email: str, password: str = "123456") -> dict:

    res = client.post("/api/login", json={"email": email, "password": password})

    assert res.status_code == 200, f"Login failed for {email}: {res.text}"

    token = res.json()["token"]

    return {"Authorization": f"Bearer {token}"}

def test_01_login_roles():

    for email in ["etudiant@univ.dz", "prof@univ.dz", "admin@univ.dz"]:

        headers = login_as(email)

        me = client.get("/api/me", headers=headers)

        assert me.status_code == 200

        assert me.json()["email"] == email

def test_02_rbac_teacher_cannot_enroll():

    prof_headers = login_as("prof@univ.dz")

    res = client.post("/api/courses/1/enroll", headers=prof_headers)

    assert res.status_code == 403

def test_03_rbac_student_cannot_create_or_generate_course():

    etud_headers = login_as("etudiant@univ.dz")

    res1 = client.post(

        "/api/courses",

        headers=etud_headers,

        json={"code": "HACK-01", "titre": "Cours Pirate", "description": "Test"},

    )

    assert res1.status_code == 403

    res2 = client.post(

        "/api/courses/generate",

        headers=etud_headers,

        json={"topic": "Securite"},

    )

    assert res2.status_code == 403

def test_04_teacher_generate_course_and_lesson():

    prof_headers = login_as("prof@univ.dz")

    res = client.post(

        "/api/courses/generate",

        headers=prof_headers,

        json={"topic": "Reseaux Informatiques"},

    )

    assert res.status_code == 200

    course_id = res.json()["id"]

    res_lesson = client.post(

        f"/api/courses/{course_id}/lessons/generate",

        headers=prof_headers,

        json={"topic": "Protocole TCP/IP"},

    )

    assert res_lesson.status_code == 200

    lessons = client.get(f"/api/courses/{course_id}/lessons", headers=prof_headers).json()

    assert len(lessons) >= 2

def test_05_student_quiz_feedback_and_assignment_tips():

    etud_headers = login_as("etudiant@univ.dz")

    res_quiz = client.post(

        "/api/lessons/4/quiz", headers=etud_headers, json={"reponse": "B"}

    )

    assert res_quiz.status_code == 200

    data = res_quiz.json()

    assert data["reussi"] is True

    assert len(data["feedback"]) > 5

    res_tips = client.post(

        "/api/assignments/1/tips",

        headers=etud_headers,

        json={"draft": "J'ai commence les routes GET /courses"},

    )

    assert res_tips.status_code == 200

    assert len(res_tips.json()["tips"]) > 5

def test_06_tutor_chat_and_admin_stats():

    etud_headers = login_as("etudiant@univ.dz")

    admin_headers = login_as("admin@univ.dz")

    res = client.post(

        "/api/chat",

        headers=etud_headers,

        json={"message": "Explique HTTP GET en une phrase simple."},

    )

    assert res.status_code == 200

    assert len(res.json()["reply"]) > 5

    stats = client.get("/api/admin/stats", headers=admin_headers)

    assert stats.status_code == 200

    assert stats.json()["nb_cours"] >= 3
