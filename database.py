import sqlite3

import hashlib

import os

DB_PATH = os.path.join(os.path.dirname(__file__), "elearning.db")

def get_db():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")

    return conn

def hash_password(password: str) -> str:

    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def init_db():

    conn = get_db()

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('etudiant', 'enseignant', 'admin'))
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT UNIQUE NOT NULL,
            titre TEXT NOT NULL,
            description TEXT NOT NULL,
            teacher_id INTEGER NOT NULL,
            FOREIGN KEY (teacher_id) REFERENCES users(id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            titre TEXT NOT NULL,
            contenu TEXT NOT NULL,
            quiz_question TEXT,
            quiz_opt_a TEXT,
            quiz_opt_b TEXT,
            quiz_opt_c TEXT,
            quiz_correct TEXT,
            FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS enrollments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            course_id INTEGER NOT NULL,
            progression INTEGER DEFAULT 0,
            UNIQUE(student_id, course_id),
            FOREIGN KEY (student_id) REFERENCES users(id),
            FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            lesson_id INTEGER NOT NULL,
            score INTEGER NOT NULL,
            reussi INTEGER NOT NULL,
            date_passage TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES users(id),
            FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            titre TEXT NOT NULL,
            description TEXT NOT NULL,
            date_limite TEXT NOT NULL,
            FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            assignment_id INTEGER NOT NULL,
            student_id INTEGER NOT NULL,
            contenu TEXT NOT NULL,
            note REAL,
            commentaire TEXT,
            date_depot TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(assignment_id, student_id),
            FOREIGN KEY (assignment_id) REFERENCES assignments(id) ON DELETE CASCADE,
            FOREIGN KEY (student_id) REFERENCES users(id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            author_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            reponse_prof TEXT,
            date_creation TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
            FOREIGN KEY (author_id) REFERENCES users(id)
        )
    """)

    conn.commit()

    cur.execute("SELECT COUNT(*) FROM users")

    if cur.fetchone()[0] == 0:

        seed_data(conn)

    conn.close()

def seed_data(conn):

    cur = conn.cursor()

    users = [

        ("Karim Mansouri", "etudiant@univ.dz", hash_password("123456"), "etudiant"),

        ("Amina Benali", "amina@univ.dz", hash_password("123456"), "etudiant"),

        ("Youssef Khelifi", "youssef@univ.dz", hash_password("123456"), "etudiant"),

        ("Pr. Ahmed Boudiaf", "prof@univ.dz", hash_password("123456"), "enseignant"),

        ("Admin Departement", "admin@univ.dz", hash_password("123456"), "admin"),

    ]

    cur.executemany(

        "INSERT INTO users (nom, email, password_hash, role) VALUES (?, ?, ?, ?)",

        users,

    )

    cur.execute("SELECT id FROM users WHERE email = 'prof@univ.dz'")

    prof_id = cur.fetchone()[0]

    cur.execute("SELECT id FROM users WHERE email = 'etudiant@univ.dz'")

    etud1_id = cur.fetchone()[0]

    cur.execute("SELECT id FROM users WHERE email = 'amina@univ.dz'")

    etud2_id = cur.fetchone()[0]

    courses = [

        (

            "GL-M2-01",

            "Genie Logiciel et Architectures Web",

            "Conception d'applications web modernes, architecture client-serveur, API REST et bonnes pratiques.",

            prof_id,

        ),

        (

            "IA-M2-02",

            "Apprentissage Automatique (Machine Learning)",

            "Introduction aux algorithmes de classification, regression lineaire, arbres de decision et evaluation.",

            prof_id,

        ),

        (

            "BD-M2-03",

            "Bases de Donnees Relationnelles et SQL",

            "Modelisation Merise/UML, normalisation 3NF, requetes SQL avancees et integrite referentielle.",

            prof_id,

        ),

    ]

    cur.executemany(

        "INSERT INTO courses (code, titre, description, teacher_id) VALUES (?, ?, ?, ?)",

        courses,

    )

    lessons = [

        (

            1,

            "Chapitre 1 : Architecture Client-Serveur et HTTP",

            "Une application web repose sur le protocole HTTP. Le client (navigateur) envoie des requetes (GET, POST, PUT, DELETE) et le serveur repond avec des donnees (HTML ou JSON).\n\nL'architecture REST permet de separer clairement le frontend (interface utilisateur) du backend (logique metier et base de donnees).",

            "Quelle methode HTTP est utilisee pour creer une nouvelle ressource sur le serveur ?",

            "GET",

            "POST",

            "DELETE",

            "B",

        ),

        (

            1,

            "Chapitre 2 : Authentification et Gestion des Roles",

            "Pour securiser une plateforme e-Learning, chaque utilisateur possede un compte avec un mot de passe hache et un role (Etudiant, Enseignant, Administrateur).\n\nLe serveur verifie le role avant d'autoriser une action sensible (comme creer un cours ou noter un devoir).",

            "Pourquoi doit-on hacher les mots de passe dans la base de donnees ?",

            "Pour les rendre plus courts",

            "Pour accelerer SQL",

            "Pour proteger les comptes en cas de fuite de donnees",

            "C",

        ),

        (

            2,

            "Chapitre 1 : Apprentissage Supervise vs Non-Supervise",

            "En apprentissage supervise, le modele apprend a partir de donnees etiquetees (ex: classification d'emails spam/non-spam).\n\nEn apprentissage non-supervise, les donnees n'ont pas d'etiquettes et l'algorithme cherche des groupes similaires (clustering K-Means).",

            "Quel algorithme appartient a l'apprentissage non-supervise ?",

            "K-Means",

            "Regression Logistique",

            "Arbre de decision supervise",

            "A",

        ),

        (

            3,

            "Chapitre 1 : Cles Primaires et Cles Etrangeres",

            "Une cle primaire (PRIMARY KEY) identifie de maniere unique chaque ligne d'une table.\n\nUne cle etrangere (FOREIGN KEY) cree un lien entre deux tables afin de garantir l'integrite referentielle.",

            "A quoi sert une cle etrangere (FOREIGN KEY) ?",

            "A trier une table par ordre alphabetique",

            "A relier deux tables entre elles",

            "A supprimer la base de donnees",

            "B",

        ),

    ]

    cur.executemany(

        """INSERT INTO lessons
           (course_id, titre, contenu, quiz_question, quiz_opt_a, quiz_opt_b, quiz_opt_c, quiz_correct)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",

        lessons,

    )

    cur.executemany(

        "INSERT INTO enrollments (student_id, course_id, progression) VALUES (?, ?, ?)",

        [

            (etud1_id, 1, 50),

            (etud1_id, 2, 0),

            (etud2_id, 1, 100),

            (etud2_id, 3, 100),

        ],

    )

    cur.execute(

        "INSERT INTO quiz_results (student_id, lesson_id, score, reussi) VALUES (?, ?, ?, ?)",

        (etud1_id, 1, 100, 1),

    )

    assignments = [

        (

            1,

            "TP 1 : Conception d'une API REST",

            "Definir les endpoints principaux (GET, POST) pour une application de gestion de cours et fournir le lien du depot.",

            "2026-12-20",

        ),

        (

            2,

            "TP 2 : Classification sur le dataset Iris",

            "Entrainer un modele de classification simple en Python (scikit-learn) et expliquer la matrice de confusion.",

            "2026-12-25",

        ),

    ]

    cur.executemany(

        "INSERT INTO assignments (course_id, titre, description, date_limite) VALUES (?, ?, ?, ?)",

        assignments,

    )

    cur.execute(

        """INSERT INTO submissions (assignment_id, student_id, contenu, note, commentaire)
           VALUES (?, ?, ?, ?, ?)""",

        (

            1,

            etud1_id,

            "Lien GitHub : https://github.com/karim-m2/tp-api-rest (endpoints GET/POST testes).",

            16.5,

            "Bon travail, code clair et bien structure.",

        ),

    )

    cur.execute(

        """INSERT INTO submissions (assignment_id, student_id, contenu, note, commentaire)
           VALUES (?, ?, ?, ?, ?)""",

        (

            1,

            etud2_id,

            "Lien GitHub : https://github.com/amina-m2/api-rest-elearning",

            None,

            None,

        ),

    )

    cur.execute(

        """INSERT INTO messages (course_id, author_id, question, reponse_prof)
           VALUES (?, ?, ?, ?)""",

        (

            1,

            etud1_id,

            "Monsieur, quelle est la difference principale entre PUT et POST dans une API REST ?",

            "POST sert a creer une nouvelle ressource, tandis que PUT sert a modifier une ressource existante.",

        ),

    )

    cur.execute(

        """INSERT INTO messages (course_id, author_id, question, reponse_prof)
           VALUES (?, ?, ?, ?)""",

        (

            2,

            etud1_id,

            "Comment choisir le bon nombre de clusters K dans l'algorithme K-Means ?",

            None,

        ),

    )

    conn.commit()
