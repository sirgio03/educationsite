import os
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TASKS_HTML = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Fiche des Tâches & Cahier des Charges — TP PFEL</title>
<style>
    @page {
        size: A4;
        margin: 1.8cm;
    }
    body {
        font-family: Arial, Helvetica, sans-serif;
        color: #000000;
        background: #ffffff;
        font-size: 10.5pt;
        line-height: 1.48;
    }
    .header-box {
        border: 2px solid #000;
        padding: 14px 18px;
        text-align: center;
        margin-bottom: 18px;
        background: #f5f5f5;
    }
    .header-box h1 {
        margin: 6px 0 4px 0;
        font-size: 16pt;
        text-transform: uppercase;
        border: none;
    }
    .header-box p {
        margin: 2px 0;
        font-size: 10pt;
    }
    h2 {
        font-size: 12.5pt;
        border-bottom: 2px solid #000;
        padding-bottom: 3px;
        margin-top: 18px;
        margin-bottom: 8px;
        page-break-after: avoid;
    }
    h3 {
        font-size: 11pt;
        margin: 12px 0 4px 0;
        background: #eeeeee;
        padding: 4px 8px;
        border-left: 4px solid #000;
        page-break-after: avoid;
    }
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 8px 0 14px 0;
        font-size: 9.5pt;
    }
    th, td {
        border: 1px solid #000;
        padding: 6px 8px;
        text-align: left;
        vertical-align: top;
    }
    th {
        background-color: #e6e6e6;
        font-weight: bold;
    }
    .box {
        border: 1px solid #000;
        padding: 10px 12px;
        margin: 10px 0;
        background: #fafafa;
        page-break-inside: avoid;
    }
    ul {
        margin: 4px 0 10px 0;
        padding-left: 20px;
    }
    li {
        margin-bottom: 4px;
    }
    code {
        font-family: "Courier New", monospace;
        background: #efefef;
        padding: 1px 4px;
        font-size: 9pt;
    }
    .check {
        font-family: "Courier New", monospace;
        font-weight: bold;
    }
    .page-break {
        page-break-before: always;
    }
</style>
</head>
<body>

<div class="header-box">
    <p><strong>Université des Sciences et de la Technologie d'Oran Mohamed Boudiaf (USTO-MB)</strong></p>
    <p>Département d'Informatique — Master 2 IA — Module PFEL</p>
    <h1>Fiche des Tâches &amp; Cahier des Charges du Projet</h1>
    <p><strong>Sujet :</strong> Conception et développement d'une plateforme de e-Learning (Gestion des cours, Interactions Enseignant-Étudiant et Suivi des apprentissages)</p>
</div>

<h2>1. Résumé du Projet Demandé</h2>
<div class="box">
    L'objectif du TP est de concevoir, modéliser, développer et tester une application web de <strong>e-Learning</strong>
    permettant à trois catégories d'utilisateurs (<strong>Étudiant</strong>, <strong>Enseignant</strong>, <strong>Administrateur</strong>)
    d'interagir sur une même plateforme tout en respectant une séparation stricte des droits d'accès (RBAC).
    <br><br>
    <strong>Projet livré :</strong> <code>EduSimple</code> (Python FastAPI + SQLite + HTML/CSS/JS pur en noir &amp; blanc).
</div>

<h2>2. Les 6 Tâches Officielles du TP (Objectifs à Réaliser)</h2>

<table>
    <thead>
        <tr>
            <th style="width:10%;">Tâche</th>
            <th style="width:28%;">Objectif Officiel</th>
            <th style="width:42%;">Travail demandé en détail</th>
            <th style="width:20%;">Où le trouver ?</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Tâche 01</strong></td>
            <td><strong>Analyser les besoins fonctionnels et non fonctionnels</strong></td>
            <td>Recenser toutes les fonctionnalités attendues (cours, quiz, devoirs, forum, suivi) ainsi que les contraintes de sécurité, simplicité et performance.</td>
            <td>Rapport PDF — Chapitre 1</td>
        </tr>
        <tr>
            <td><strong>Tâche 02</strong></td>
            <td><strong>Identifier les acteurs et spécifier les cas d'utilisation</strong></td>
            <td>Définir les 3 acteurs (Étudiant, Enseignant, Admin), leurs droits exacts et dessiner le diagramme de cas d'utilisation UML.</td>
            <td>Rapport PDF — Chapitre 3.1</td>
        </tr>
        <tr>
            <td><strong>Tâche 03</strong></td>
            <td><strong>Élaborer les diagrammes UML d'architecture et de séquence</strong></td>
            <td>Présenter l'architecture 3-tiers (Client / API REST / SQLite) et un diagramme de séquence métier (ex : passage d'un quiz et calcul de progression).</td>
            <td>Rapport PDF — Chapitres 2 &amp; 3.3</td>
        </tr>
        <tr>
            <td><strong>Tâche 04</strong></td>
            <td><strong>Concevoir le modèle relationnel de données (3NF)</strong></td>
            <td>Concevoir les tables SQLite normalisées avec clés primaires et clés étrangères : <code>users</code>, <code>courses</code>, <code>lessons</code>, <code>enrollments</code>, <code>quiz_results</code>, <code>assignments</code>, <code>submissions</code>, <code>messages</code>.</td>
            <td><code>database.py</code> &amp; Rapport Ch. 3.2</td>
        </tr>
        <tr>
            <td><strong>Tâche 05</strong></td>
            <td><strong>Développer l'application web adaptée aux rôles</strong></td>
            <td>Implémenter l'API REST sécurisée (<code>app.py</code>) et l'interface web (<code>static/</code>) avec un espace distinct pour chaque rôle (sans conflit de permissions).</td>
            <td><code>app.py</code> &amp; dossier <code>static/</code></td>
        </tr>
        <tr>
            <td><strong>Tâche 06</strong></td>
            <td><strong>Tester et valider les fonctionnalités réalisées</strong></td>
            <td>Écrire et exécuter des tests automatisés vérifiant la connexion, la sécurité des rôles (HTTP 403), les quiz, la progression et le forum.</td>
            <td><code>test_app.py</code> (5/5 PASSED)</td>
        </tr>
    </tbody>
</table>

<h2>3. Liste Détaillée des Tâches Fonctionnelles par Rôle</h2>

<h3>A. Tâches de l'Étudiant (Compte : etudiant@univ.dz / 123456)</h3>
<ul>
    <li><span class="check">[✓]</span> Se connecter avec son email et mot de passe.</li>
    <li><span class="check">[✓]</span> Consulter la liste des cours disponibles et cliquer sur <strong>S'inscrire</strong>.</li>
    <li><span class="check">[✓]</span> Ouvrir un cours, lire le contenu des leçons et répondre au <strong>Quiz</strong> de validation.</li>
    <li><span class="check">[✓]</span> Vérifier dans <strong>2. Ma Progression</strong> que le pourcentage (%) augmente automatiquement après un quiz réussi.</li>
    <li><span class="check">[✓]</span> Consulter <strong>3. Mes Devoirs</strong>, déposer un lien/texte et voir sa note sur 20 + commentaire du prof.</li>
    <li><span class="check">[✓]</span> Poser une question à l'enseignant dans <strong>4. Forum Questions</strong>.</li>
</ul>

<h3>B. Tâches de l'Enseignant (Compte : prof@univ.dz / 123456)</h3>
<ul>
    <li><span class="check">[✓]</span> Créer de nouveaux cours (Code, Titre, Description) — <em>un enseignant ne s'inscrit jamais comme étudiant</em>.</li>
    <li><span class="check">[✓]</span> Ajouter de nouvelles leçons avec leur question de quiz et la bonne réponse.</li>
    <li><span class="check">[✓]</span> Ajouter/inscrire de nouveaux étudiants dans <strong>2. Liste des Etudiants</strong> et voir les moyennes.</li>
    <li><span class="check">[✓]</span> Créer un devoir, voir les soumissions des étudiants et attribuer une note sur 20 + remarque.</li>
    <li><span class="check">[✓]</span> Répondre aux questions posées par les étudiants dans <strong>4. Questions Etudiants</strong>.</li>
    <li><span class="check">[✓]</span> Suivre l'avancement global de toute la classe dans <strong>5. Suivi Classe</strong>.</li>
</ul>

<h3>C. Tâches de l'Administrateur (Compte : admin@univ.dz / 123456)</h3>
<ul>
    <li><span class="check">[✓]</span> Consulter les statistiques globales (nb étudiants, enseignants, cours, leçons, devoirs, messages).</li>
    <li><span class="check">[✓]</span> Consulter l'annuaire complet des utilisateurs et superviser les cours et le forum.</li>
</ul>

<div class="page-break"></div>

<h2>4. Checklist Complète Avant de Rendre le Projet</h2>
<table>
    <thead>
        <tr>
            <th style="width:10%;">Statut</th>
            <th style="width:32%;">Élément à préparer / vérifier</th>
            <th style="width:58%;">Action exacte à faire</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>[ ] 1</strong></td>
            <td><strong>Mettre votre Nom &amp; Groupe sur le rapport</strong></td>
            <td>Ouvrir <code>generate_docs.py</code>, modifier les lignes 6 et 7 (<code>STUDENT_NAME</code> et <code>STUDENT_GROUP</code>), puis exécuter <code>python generate_docs.py</code> pour mettre à jour <code>Rapport_PFEL_EduSimple.pdf</code>.</td>
        </tr>
        <tr>
            <td><strong>[ ] 2</strong></td>
            <td><strong>Vérifier le lancement du site</strong></td>
            <td>Double-cliquer sur <code>lancer_projet.bat</code> et ouvrir <code>http://127.0.0.1:8001</code>. Tester les 3 boutons de connexion (Étudiant, Enseignant, Admin).</td>
        </tr>
        <tr>
            <td><strong>[ ] 3</strong></td>
            <td><strong>Vérifier les tests automatisés</strong></td>
            <td>Ouvrir un terminal dans <code>elearning_simple</code> et lancer <code>python -m pytest test_app.py -v</code> (doit afficher <strong>5 passed</strong>).</td>
        </tr>
        <tr>
            <td><strong>[ ] 4</strong></td>
            <td><strong>Lire le Guide de Soutenance</strong></td>
            <td>Lire <code>Guide_Soutenance_Explication.pdf</code> (2 pages) pour connaître le scénario de démo en 3 minutes et les réponses aux questions du jury.</td>
        </tr>
        <tr>
            <td><strong>[ ] 5</strong></td>
            <td><strong>Préparer le dossier à remettre</strong></td>
            <td>Remettre le dossier complet <code>elearning_simple/</code> (compressé en <code>.zip</code>) contenant le code + la base SQLite + <code>Rapport_PFEL_EduSimple.pdf</code>.</td>
        </tr>
    </tbody>
</table>

<h2>5. Inventaire des Fichiers du Dossier <code>elearning_simple/</code></h2>
<table>
    <thead>
        <tr><th>Fichier</th><th>Utilité</th></tr>
    </thead>
    <tbody>
        <tr><td><code>app.py</code></td><td>Serveur backend Python (FastAPI) — toutes les routes API et vérifications de rôles.</td></tr>
        <tr><td><code>database.py</code></td><td>Création des 8 tables SQLite (<code>elearning.db</code>) et données initiales de test.</td></tr>
        <tr><td><code>static/index.html</code></td><td>Page web principale (écran de connexion + interface dynamique).</td></tr>
        <tr><td><code>static/style.css</code></td><td>Style minimaliste noir et blanc (tableaux, formulaires, boutons).</td></tr>
        <tr><td><code>static/script.js</code></td><td>Appels API en JavaScript pur (<code>fetch</code>) et affichage par rôle.</td></tr>
        <tr><td><code>test_app.py</code></td><td>Suite de 5 tests automatisés (Pytest) vérifiant la sécurité et la logique métier.</td></tr>
        <tr><td><code>lancer_projet.bat</code></td><td>Fichier Windows pour démarrer le serveur en un double-clic.</td></tr>
        <tr><td><code>Rapport_PFEL_EduSimple.pdf</code></td><td>Rapport académique complet à imprimer ou envoyer au professeur.</td></tr>
        <tr><td><code>Guide_Soutenance_Explication.pdf</code></td><td>Fiche mémo personnelle pour présenter et expliquer le projet à l'oral.</td></tr>
        <tr><td><code>Fiche_Taches_TP_PFEL.pdf</code></td><td>Ce document : cahier des charges complet et checklist des tâches.</td></tr>
    </tbody>
</table>

</body>
</html>
"""


def main():
    html_path = os.path.join(BASE_DIR, "Fiche_Taches_TP_PFEL.html")
    pdf_path = os.path.join(BASE_DIR, "Fiche_Taches_TP_PFEL.pdf")

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(TASKS_HTML)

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
    print(f"[OK] PDF des taches genere : {pdf_path}")


if __name__ == "__main__":
    main()
