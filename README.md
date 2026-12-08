# EduSimple — Plateforme de e-Learning (TP Module PFEL)

Plateforme web simple en **noir et blanc**, facile a comprendre, installer et presenter en soutenance.

## 1. Technologies utilisees
- **Backend :** Python 3 + FastAPI (`app.py`)
- **Base de donnees :** SQLite (`database.py` -> `elearning.db`)
- **Frontend :** HTML5 + CSS3 + JavaScript pur (`static/index.html`, `style.css`, `script.js`)
- **Tests :** Pytest (`test_app.py`)

## 2. Comment lancer le projet
1. Double-cliquez sur **`lancer_projet.bat`** (ou lancez `python app.py` dans un terminal).
2. Ouvrez votre navigateur sur : **http://127.0.0.1:8001**

## 3. Comptes de demonstration (Mot de passe : `123456`)
| Role | Email | Mot de passe |
| :--- | :--- | :--- |
| **Etudiant** | `etudiant@univ.dz` | `123456` |
| **Enseignant** | `prof@univ.dz` | `123456` |
| **Administrateur** | `admin@univ.dz` | `123456` |

## 4. Lancer les tests automatises
```bash
python -m pytest test_app.py -v
```

## 5. Documents inclus pour le rendu & la soutenance
- `Rapport_PFEL_EduSimple.pdf` : Rapport academique complet (6 chapitres + diagrammes UML noir & blanc).
- `Guide_Soutenance_Explication.pdf` : Fiche simple pour savoir exactement comment expliquer le projet devant le professeur.
- `generate_docs.py` : Script Python permettant de regenerer les PDF si vous modifiez le nom/prenom de l'etudiant.
