import os
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HTML_CONTENT = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Explication Complète des Tâches — Projet PFEE / PFEL</title>
<style>
    @page {
        size: A4 portrait;
        margin: 1.8cm 1.8cm 1.8cm 1.8cm;
        @bottom-center {
            content: "Guide d'Explication des Tâches PFEE / PFEL  —  Page " counter(page) " / " counter(pages);
            font-family: Arial, Helvetica, sans-serif;
            font-size: 8.5pt;
            color: #555555;
        }
    }

    * {
        box-sizing: border-box;
    }

    body {
        font-family: Arial, Helvetica, sans-serif;
        color: #111111;
        background: #ffffff;
        font-size: 10.5pt;
        line-height: 1.55;
        margin: 0;
        padding: 0;
    }

    .doc-header {
        border-top: 3px solid #000000;
        border-bottom: 2px solid #000000;
        padding: 18px 0;
        margin-bottom: 22px;
    }

    .doc-kicker {
        font-size: 8.5pt;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: #444444;
        margin-bottom: 6px;
        font-weight: bold;
    }

    .doc-title {
        font-size: 20pt;
        font-weight: bold;
        margin: 0 0 6px 0;
        color: #000000;
    }

    .doc-subtitle {
        font-size: 10.5pt;
        color: #333333;
        margin: 0;
    }

    h2 {
        font-size: 13.5pt;
        border-bottom: 1.5px solid #000000;
        padding-bottom: 4px;
        margin-top: 24px;
        margin-bottom: 12px;
        page-break-after: avoid;
    }

    .intro-box {
        border: 1px solid #000000;
        background: #f7f7f7;
        padding: 14px 16px;
        margin-bottom: 18px;
        page-break-inside: avoid;
    }

    .task-card {
        border: 1px solid #000000;
        margin-bottom: 16px;
        page-break-inside: avoid;
    }

    .task-card-header {
        background: #111111;
        color: #ffffff;
        padding: 8px 14px;
        font-weight: bold;
        font-size: 11pt;
        display: flex;
        justify-content: space-between;
    }

    .task-card-body {
        padding: 12px 14px;
    }

    .task-row {
        margin-bottom: 8px;
    }

    .task-row:last-child {
        margin-bottom: 0;
    }

    .label {
        font-weight: bold;
        text-transform: uppercase;
        font-size: 8.5pt;
        letter-spacing: 0.5px;
        color: #000000;
        display: inline-block;
        margin-right: 6px;
    }

    .tip-box {
        background: #f4f4f4;
        border-left: 3px solid #000000;
        padding: 8px 12px;
        margin-top: 8px;
        font-size: 9.8pt;
    }

    table {
        width: 100%;
        border-collapse: collapse;
        margin: 12px 0 18px 0;
        font-size: 9.5pt;
        page-break-inside: avoid;
    }

    th, td {
        border: 1px solid #000000;
        padding: 8px 10px;
        text-align: left;
        vertical-align: top;
    }

    th {
        background: #e9e9e9;
        font-weight: bold;
    }

    code {
        font-family: "Courier New", monospace;
        background: #f0f0f0;
        padding: 1px 4px;
        font-size: 9pt;
        border: 1px solid #dddddd;
    }

    ul {
        margin: 6px 0 12px 0;
        padding-left: 20px;
    }

    li {
        margin-bottom: 5px;
    }

    .page-break {
        page-break-before: always;
    }
</style>
</head>
<body>

<div class="doc-header">
    <div class="doc-kicker">USTO-MB · Master 2 IA / Génie Logiciel · Module PFEL / PFEE</div>
    <h1 class="doc-title">Explication Claire des Tâches du Projet</h1>
    <p class="doc-subtitle">Tout ce qu'il faut comprendre, faire et savoir expliquer pour réussir la plateforme de e-Learning (<strong>EduSimple</strong>)</p>
</div>

<div class="intro-box">
    <strong>De quoi parle le projet ?</strong><br>
    Le sujet demande de concevoir et développer une <strong>plateforme de e-Learning</strong> qui facilite trois choses :<br>
    1) <strong>La gestion des cours</strong> (créer des cours, ajouter des leçons, s'inscrire) ;<br>
    2) <strong>Les interactions entre enseignants et étudiants</strong> (forum de questions/réponses, devoirs et notes) ;<br>
    3) <strong>Le suivi des apprentissages</strong> (quiz de validation et calcul automatique du % de progression).
</div>

<h2>1. Explication détaillée des 6 Tâches du Travail</h2>

<!-- TACHE 1 -->
<div class="task-card">
    <div class="task-card-header">
        <span>TÂCHE 01 — Analyser les besoins fonctionnels et non fonctionnels</span>
        <span>Analyse &amp; Cahier des Charges</span>
    </div>
    <div class="task-card-body">
        <div class="task-row">
            <span class="label">Ce qu'il faut faire :</span>
            Lister tout ce que la plateforme doit faire (besoins fonctionnels) et comment elle doit fonctionner techniquement (besoins non fonctionnels : sécurité, rapidité, simplicité).
        </div>
        <div class="task-row">
            <span class="label">Dans notre projet :</span>
            On a défini 11 besoins fonctionnels (connexion, inscription aux cours, lecture de leçons, passage de quiz, suivi de progression, dépôt de devoirs, notation, forum, statistiques admin) et 4 exigences non fonctionnelles (mots de passe hachés en SHA-256, contrôle des rôles, légèreté avec SQLite, interface simple).
        </div>
        <div class="tip-box">
            <strong>Comment l'expliquer simplement :</strong> « Avant de coder, j'ai listé les fonctionnalités attendues par chaque utilisateur et les règles de sécurité à respecter, comme l'interdiction pour un étudiant de créer un cours. »
        </div>
    </div>
</div>

<!-- TACHE 2 -->
<div class="task-card">
    <div class="task-card-header">
        <span>TÂCHE 02 — Identifier les acteurs et spécifier les cas d'utilisation</span>
        <span>Modélisation UML</span>
    </div>
    <div class="task-card-body">
        <div class="task-row">
            <span class="label">Ce qu'il faut faire :</span>
            Identifier qui utilise le site (les acteurs) et ce que chacun a le droit de faire (les cas d'utilisation).
        </div>
        <div class="task-row">
            <span class="label">Les 3 acteurs du système :</span>
            <ul>
                <li><strong>Étudiant :</strong> s'inscrit aux cours, lit les leçons, passe les quiz, dépose ses devoirs, pose des questions sur le forum et suit sa progression.</li>
                <li><strong>Enseignant :</strong> crée des cours et des leçons, ajoute des étudiants, corrige et note les devoirs (/20), répond aux questions du forum et suit toute la classe.</li>
                <li><strong>Administrateur :</strong> supervise l'ensemble du système (statistiques globales et liste des utilisateurs).</li>
            </ul>
        </div>
        <div class="tip-box">
            <strong>Point important :</strong> Un enseignant ne peut <strong>pas</strong> s'inscrire à un cours comme étudiant, et un étudiant ne peut <strong>pas</strong> noter un devoir.
        </div>
    </div>
</div>

<!-- TACHE 3 -->
<div class="task-card">
    <div class="task-card-header">
        <span>TÂCHE 03 — Élaborer les diagrammes UML d'architecture et de séquence</span>
        <span>Conception Technique</span>
    </div>
    <div class="task-card-body">
        <div class="task-row">
            <span class="label">Ce qu'il faut faire :</span>
            Montrer comment les différentes parties du logiciel communiquent entre elles (architecture) et dans quel ordre les actions se déroulent (diagramme de séquence).
        </div>
        <div class="task-row">
            <span class="label">Dans notre projet :</span>
            On utilise une <strong>architecture 3-tiers</strong> très classique :
            1) Le navigateur (HTML/CSS/JS) envoie une requête HTTP ;
            2) Le serveur Python FastAPI (<code>app.py</code>) vérifie le rôle et exécute la logique ;
            3) La base de données SQLite (<code>elearning.db</code>) enregistre ou lit les données.
            Le diagramme de séquence montre étape par étape ce qui se passe quand un étudiant valide un quiz.
        </div>
    </div>
</div>

<!-- TACHE 4 -->
<div class="task-card page-break">
    <div class="task-card-header">
        <span>TÂCHE 04 — Concevoir le modèle relationnel de données (Base de Données)</span>
        <span>Fichier : database.py</span>
    </div>
    <div class="task-card-body">
        <div class="task-row">
            <span class="label">Ce qu'il faut faire :</span>
            Créer les tables de la base de données avec des clés primaires (<code>PRIMARY KEY</code>) et des clés étrangères (<code>FOREIGN KEY</code>) pour relier les informations proprement (3ème Forme Normale).
        </div>
        <div class="task-row">
            <span class="label">Les 8 tables créées dans <code>database.py</code> :</span>
            <ul>
                <li><code>users</code> : les comptes (id, nom, email, password_hash, role).</li>
                <li><code>courses</code> : les cours (id, code, titre, description, teacher_id).</li>
                <li><code>lessons</code> : les chapitres d'un cours + la question du quiz (A, B, C et bonne réponse).</li>
                <li><code>enrollments</code> : lie un étudiant à un cours et stocke sa <code>progression</code> (0 à 100%).</li>
                <li><code>quiz_results</code> : enregistre chaque quiz passé par un étudiant (score, réussi ou non).</li>
                <li><code>assignments</code> : les devoirs publiés par le professeur avec date limite.</li>
                <li><code>submissions</code> : les travaux rendus par les étudiants + la note (/20) et le commentaire.</li>
                <li><code>messages</code> : les questions des étudiants sur le forum et la réponse du professeur.</li>
            </ul>
        </div>
    </div>
</div>

<!-- TACHE 5 -->
<div class="task-card">
    <div class="task-card-header">
        <span>TÂCHE 05 — Développer l'application web adaptée aux rôles</span>
        <span>Fichiers : app.py &amp; static/</span>
    </div>
    <div class="task-card-body">
        <div class="task-row">
            <span class="label">Ce qu'il faut faire :</span>
            Programmer le serveur (backend) et les pages web (frontend) pour que chaque rôle voie uniquement les menus et actions qui le concernent.
        </div>
        <div class="task-row">
            <span class="label">Comment ça fonctionne :</span>
            <ul>
                <li>Quand on se connecte sur <code>/api/login</code>, le serveur génère un <strong>token</strong> unique.</li>
                <li>Le frontend (<code>static/script.js</code>) garde ce token et l'envoie à chaque requête.</li>
                <li>Dans <code>app.py</code>, la fonction <code>require_roles([...])</code> bloque toute action non autorisée (erreur <code>403</code>).</li>
                <li>L'interface s'adapte automatiquement : un étudiant voit « S'inscrire », « Passer le quiz », « Déposer un devoir » ; un professeur voit « Créer un cours », « Liste des étudiants », « Noter les soumissions ».</li>
            </ul>
        </div>
    </div>
</div>

<!-- TACHE 6 -->
<div class="task-card">
    <div class="task-card-header">
        <span>TÂCHE 06 — Tester et valider les fonctionnalités réalisées</span>
        <span>Fichier : test_app.py</span>
    </div>
    <div class="task-card-body">
        <div class="task-row">
            <span class="label">Ce qu'il faut faire :</span>
            Vérifier que l'application fonctionne sans bug et que la sécurité des rôles est bien respectée.
        </div>
        <div class="task-row">
            <span class="label">Les 5 tests automatisés dans <code>test_app.py</code> :</span>
            <ul>
                <li><strong>Test 1 :</strong> Vérifie que les 3 comptes (Étudiant, Enseignant, Admin) arrivent bien à se connecter.</li>
                <li><strong>Test 2 :</strong> Vérifie qu'un enseignant est bloqué (403) s'il essaie de s'inscrire à un cours comme étudiant.</li>
                <li><strong>Test 3 :</strong> Vérifie qu'un étudiant est bloqué (403) s'il essaie de créer un cours.</li>
                <li><strong>Test 4 :</strong> Vérifie qu'un étudiant qui réussit un quiz voit sa progression passer à 100%.</li>
                <li><strong>Test 5 :</strong> Vérifie l'envoi d'une question sur le forum, la réponse du prof et les statistiques admin.</li>
            </ul>
        </div>
        <div class="tip-box">
            <strong>Commande pour lancer les tests :</strong> <code>python -m pytest test_app.py -v</code> (tous les 5 tests passent en vert).
        </div>
    </div>
</div>

<h2 class="page-break">2. Vue d'ensemble : Comment fonctionne chaque page du site</h2>

<table>
    <thead>
        <tr>
            <th style="width:22%;">Onglet / Page</th>
            <th style="width:39%;">Ce que fait l'Étudiant</th>
            <th style="width:39%;">Ce que fait l'Enseignant</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>1. Cours &amp; Leçons</strong></td>
            <td>Voit tous les cours, clique sur <em>S'inscrire</em>, ouvre les leçons et répond au quiz pour valider le chapitre.</td>
            <td>Crée de nouveaux cours, ajoute des leçons avec leur quiz, voit le nombre d'étudiants inscrits.</td>
        </tr>
        <tr>
            <td><strong>2. Progression / Suivi</strong></td>
            <td>Voit sa propre barre de progression (%) et le nombre de quiz réussis par cours.</td>
            <td>Voit un tableau récapitulatif de la progression de tous les étudiants de la classe.</td>
        </tr>
        <tr>
            <td><strong>3. Devoirs &amp; Notes</strong></td>
            <td>Dépose son travail (lien GitHub ou texte) et consulte sa note sur 20 + remarque du professeur.</td>
            <td>Publie de nouveaux devoirs, consulte les travaux remis et attribue une note sur 20 + commentaire.</td>
        </tr>
        <tr>
            <td><strong>4. Forum Questions</strong></td>
            <td>Choisit un cours et pose une question à l'enseignant.</td>
            <td>Lit les questions des étudiants et publie la réponse officielle.</td>
        </tr>
        <tr>
            <td><strong>5. Liste des Étudiants</strong></td>
            <td><em>Non accessible aux étudiants.</em></td>
            <td>Ajoute un nouvel étudiant dans le système (avec inscription directe à un cours) et consulte les moyennes.</td>
        </tr>
    </tbody>
</table>

<h2>3. Guide Rapide : Lancer le Projet &amp; Préparer le Rendu</h2>

<table>
    <thead>
        <tr>
            <th style="width:12%;">Étape</th>
            <th style="width:32%;">Action</th>
            <th style="width:56%;">Détails</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Étape 1</strong></td>
            <td><strong>Lancer le site web</strong></td>
            <td>Double-cliquer sur <code>lancer_projet.bat</code> (ou exécuter <code>python app.py</code>), puis ouvrir <strong>http://127.0.0.1:8001</strong> dans le navigateur.</td>
        </tr>
        <tr>
            <td><strong>Étape 2</strong></td>
            <td><strong>Tester les 3 rôles</strong></td>
            <td>Sur la page de connexion, cliquer directement sur les boutons <strong>Etudiant</strong>, <strong>Enseignant</strong> ou <strong>Admin</strong> (mot de passe : <code>123456</code>).</td>
        </tr>
        <tr>
            <td><strong>Étape 3</strong></td>
            <td><strong>Personnaliser le rapport</strong></td>
            <td>Ouvrir <code>generate_docs.py</code>, remplacer <code>STUDENT_NAME</code> et <code>STUDENT_GROUP</code> par votre nom et groupe, puis lancer <code>python generate_docs.py</code>.</td>
        </tr>
        <tr>
            <td><strong>Étape 4</strong></td>
            <td><strong>Vérifier les fichiers à rendre</strong></td>
            <td>
                Le dossier <code>elearning_simple/</code> contient déjà tout le nécessaire :<br>
                • Le code source complet (<code>app.py</code>, <code>database.py</code>, <code>static/</code>, <code>test_app.py</code>)<br>
                • Le rapport officiel à remettre : <code>Rapport_PFEL_EduSimple.pdf</code><br>
                • La fiche mémo pour l'oral : <code>Guide_Soutenance_Explication.pdf</code>
            </td>
        </tr>
    </tbody>
</table>

</body>
</html>
"""


def main():
    html_path = os.path.join(BASE_DIR, "Explication_Taches_PFEE.html")
    pdf_path = os.path.join(BASE_DIR, "Explication_Taches_PFEE.pdf")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)

    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    edge_exe = next((p for p in edge_paths if os.path.exists(p)), None)
    if not edge_exe:
        raise RuntimeError("Microsoft Edge introuvable.")

    file_url = "file:///" + html_path.replace("\\", "/")
    subprocess.run(
        [
            edge_exe,
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            file_url,
        ],
        check=True,
    )
    print(f"[OK] PDF genere : {pdf_path}")


if __name__ == "__main__":
    main()
