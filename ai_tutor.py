import json

import re

import urllib.request

import urllib.error

from typing import List, Dict, Optional

from config import GEMINI_API_KEY, GEMINI_MODEL, SYSTEM_PROMPT

def _call_model(system_prompt: str, user_prompt: str, max_tokens: int = 700) -> str:

    if not GEMINI_API_KEY:

        return ""

    payload = {

        "system_instruction": {"parts": [{"text": system_prompt}]},

        "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],

        "generationConfig": {

            "temperature": 0.4,

            "maxOutputTokens": max_tokens,

        },

    }

    url = (

        f"https://generativelanguage.googleapis.com/v1beta/models/"

        f"{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"

    )

    req = urllib.request.Request(

        url,

        data=json.dumps(payload).encode("utf-8"),

        headers={"Content-Type": "application/json"},

    )

    try:

        with urllib.request.urlopen(req, timeout=25) as resp:

            data = json.loads(resp.read().decode("utf-8"))

            candidates = data.get("candidates", [])

            if candidates:

                parts = candidates[0].get("content", {}).get("parts", [])

                return "".join(p.get("text", "") for p in parts).strip()

    except Exception:

        return ""

    return ""

def _extract_json(raw_text: str) -> Optional[dict]:

    if not raw_text:

        return None

    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text.strip(), flags=re.MULTILINE)

    try:

        return json.loads(cleaned)

    except Exception:

        match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)

        if match:

            try:

                return json.loads(match.group(0))

            except Exception:

                return None

    return None

def generate_course_with_lessons(topic: str) -> dict:

    sys_p = (

        "Tu es un assistant pedagogique universitaire. "

        "Reponds UNIQUEMENT avec un objet JSON valide, sans texte autour."

    )

    usr_p = f"""Cree un cours de niveau Master sur le sujet : "{topic}".
Retourne exactement ce format JSON :
{{
  "code": "CODE-01",
  "titre": "Titre clair du cours en francais",
  "description": "Description en 2 phrases.",
  "lessons": [
    {{
      "titre": "Chapitre 1 : ...",
      "contenu": "Explication claire en 2 paragraphes.",
      "quiz_question": "Question de comprehension ?",
      "quiz_opt_a": "Choix A",
      "quiz_opt_b": "Choix B",
      "quiz_opt_c": "Choix C",
      "quiz_correct": "A"
    }},
    {{
      "titre": "Chapitre 2 : ...",
      "contenu": "Explication claire en 2 paragraphes.",
      "quiz_question": "Question de comprehension ?",
      "quiz_opt_a": "Choix A",
      "quiz_opt_b": "Choix B",
      "quiz_opt_c": "Choix C",
      "quiz_correct": "B"
    }}
  ]
}}"""

    raw = _call_model(sys_p, usr_p, max_tokens=1000)

    parsed = _extract_json(raw)

    if parsed and parsed.get("titre") and isinstance(parsed.get("lessons"), list):

        return parsed

    short_code = re.sub(r"[^A-Z0-9]", "", topic.upper())[:4] or "MOD"

    return {

        "code": f"{short_code}-M2",

        "titre": topic.strip().capitalize(),

        "description": f"Cours complet consacré à l'étude de : {topic.strip()}.",

        "lessons": [

            {

                "titre": f"Chapitre 1 : Introduction à {topic.strip()}",

                "contenu": f"Ce chapitre présente les concepts fondamentaux de {topic.strip()} ainsi que ses principales applications pratiques.",

                "quiz_question": f"Quel est l'objectif principal de l'étude de {topic.strip()} ?",

                "quiz_opt_a": "Comprendre les bases théoriques et pratiques",

                "quiz_opt_b": "Ignorer l'architecture logicielle",

                "quiz_opt_c": "Supprimer les données",

                "quiz_correct": "A",

            }

        ],

    }

def generate_lesson_and_quiz(course_title: str, topic: str) -> dict:

    sys_p = (

        "Tu es un professeur d'informatique. "

        "Reponds UNIQUEMENT avec un objet JSON valide, sans texte autour."

    )

    usr_p = f"""Pour le cours "{course_title}", cree une lecon sur le chapitre : "{topic}".
Retourne exactement ce JSON :
{{
  "titre": "Chapitre : {topic}",
  "contenu": "Explication pedagogique claire en 2 ou 3 paragraphes.",
  "quiz_question": "Une question de quiz pertinente ?",
  "quiz_opt_a": "Option A",
  "quiz_opt_b": "Option B",
  "quiz_opt_c": "Option C",
  "quiz_correct": "B"
}}"""

    raw = _call_model(sys_p, usr_p, max_tokens=700)

    parsed = _extract_json(raw)

    if parsed and parsed.get("titre") and parsed.get("contenu"):

        return parsed

    return {

        "titre": f"Chapitre : {topic.strip()}",

        "contenu": f"Présentation structurée des notions clés liées à {topic.strip()} dans le cadre du module {course_title}.",

        "quiz_question": f"Quelle affirmation décrit le mieux {topic.strip()} ?",

        "quiz_opt_a": "C'est une notion hors sujet",

        "quiz_opt_b": "C'est un concept clé de ce chapitre",

        "quiz_opt_c": "Aucune de ces réponses",

        "quiz_correct": "B",

    }

def generate_quiz_feedback(

    lesson_title: str,

    question: str,

    chosen_text: str,

    correct_text: str,

    is_correct: bool,

) -> str:

    sys_p = "Tu es un tuteur pedagogique bienveillant. Reponds en francais en 2 phrases maximum."

    if is_correct:

        usr_p = (

            f"L'etudiant a bien repondu a la question '{question}' (reponse : '{chosen_text}') "

            f"pour la lecon '{lesson_title}'. Felicite-le brievement et rappelle l'idee cle."

        )

    else:

        usr_p = (

            f"L'etudiant a choisi '{chosen_text}' au lieu de '{correct_text}' pour la question '{question}' "

            f"dans la lecon '{lesson_title}'. Explique simplement pourquoi la bonne reponse est '{correct_text}' et donne un conseil."

        )

    reply = _call_model(sys_p, usr_p, max_tokens=180)

    if reply:

        return reply

    if is_correct:

        return "Bravo ! Vous maîtrisez ce point essentiel du chapitre."

    return f"Ce n'est pas tout à fait ça. Retenez que la bonne réponse est « {correct_text} ». Relisez le paragraphe correspondant."

def generate_assignment_tips(assignment_title: str, assignment_desc: str, draft: str) -> str:

    sys_p = (

        "Tu es un assistant pedagogique. Donne 2 ou 3 conseils concrets et courts en francais "

        "pour ameliorer le travail de l'etudiant sans faire le devoir a sa place."

    )

    usr_p = (

        f"Devoir : {assignment_title}\n"

        f"Consigne : {assignment_desc}\n"

        f"Travail actuel de l'etudiant : {draft or '(aucun texte saisi pour le moment)'}\n"

        "Donne des conseils clairs pour reussir ce devoir."

    )

    reply = _call_model(sys_p, usr_p, max_tokens=260)

    return reply or "Vérifiez que votre rendu répond bien à chaque point de la consigne, incluez des tests clairs et expliquez votre démarche."

def ask_tutor(

    message: str,

    user_role: str = "etudiant",

    course_context: Optional[str] = None,

    history: Optional[List[Dict[str, str]]] = None,

) -> dict:

    if not GEMINI_API_KEY:

        return {"reply": "Assistant indisponible (configuration manquante)."}

    context_info = f"Utilisateur connecte : role = {user_role}."

    if course_context:

        context_info += f" Module concerne : {course_context}."

    full_system_prompt = f"{SYSTEM_PROMPT}\n\nContexte actuel : {context_info}"

    contents = []

    if history:

        for turn in history[-6:]:

            role = "model" if turn.get("sender") == "bot" else "user"

            text = (turn.get("text") or "").strip()

            if text:

                contents.append({"role": role, "parts": [{"text": text}]})

    contents.append({"role": "user", "parts": [{"text": message.strip()}]})

    payload = {

        "system_instruction": {"parts": [{"text": full_system_prompt}]},

        "contents": contents,

        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 400},

    }

    url = (

        f"https://generativelanguage.googleapis.com/v1beta/models/"

        f"{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"

    )

    req = urllib.request.Request(

        url,

        data=json.dumps(payload).encode("utf-8"),

        headers={"Content-Type": "application/json"},

    )

    try:

        with urllib.request.urlopen(req, timeout=20) as resp:

            data = json.loads(resp.read().decode("utf-8"))

            candidates = data.get("candidates", [])

            if candidates:

                parts = candidates[0].get("content", {}).get("parts", [])

                text = "".join(p.get("text", "") for p in parts).strip()

                if text:

                    return {"reply": text}

    except Exception:

        pass

    return {"reply": "Désolé, je n'ai pas pu répondre pour le moment. Réessayez."}
