import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_env():

    env_path = os.path.join(BASE_DIR, ".env")

    if not os.path.exists(env_path):

        return

    with open(env_path, "r", encoding="utf-8") as f:

        for line in f:

            line = line.strip()

            if not line or line.startswith("#") or "=" not in line:

                continue

            key, val = line.split("=", 1)

            os.environ.setdefault(key.strip(), val.strip())

load_env()

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-lite-latest")

SYSTEM_PROMPT = """Tu es l'assistant pedagogique de la plateforme de e-Learning EduSimple.
Tes regles :
1. Reponds toujours en francais, de maniere claire, structuree et concise (150 mots max).
2. Adapte ton explication au niveau d'un etudiant en informatique avec des exemples simples.
3. Pour les devoirs ou quiz, donne des conseils et indices pedagogiques sans donner directement la reponse brute.
4. Reste poli, encourageant et concentre uniquement sur l'aide a l'apprentissage."""
