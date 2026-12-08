import os
import subprocess

STUDENT_NAME = "Siradj Mounir Lamri"
STUDENT_GROUP = "Master 2 IA — Groupe 2"
GITHUB_URL = "https://github.com/sirgio03/educationsite"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

REPORT_HTML = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<title>Rapport TP PFEL - EduSimple - {STUDENT_NAME}</title>
<style>
    @page {{
        size: A4;
        margin: 1.7cm;
        @bottom-center {{
            content: "{STUDENT_NAME} — {STUDENT_GROUP} · USTO-MB PFEL   |   Page " counter(page) " / " counter(pages);
            font-family: Arial, Helvetica, sans-serif;
            font-size: 8.5pt;
            color: #555555;
        }}
    }}
    body {{
        font-family: Arial, Helvetica, sans-serif;
        color: #111111;
        background: #ffffff;
        font-size: 10.2pt;
        line-height: 1.5;
    }}
    .cover {{
        text-align: center;
        border: 2px solid #111111;
        padding: 28px 28px;
        page-break-after: always;
        min-height: 85vh;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }}
    .cover-top {{
        font-size: 10.5pt;
        font-weight: bold;
        border-bottom: 1.5px solid #111111;
        padding-bottom: 12px;
    }}
    .cover-title {{
        margin: 22px 0;
    }}
    .cover-title h1 {{
        font-size: 26pt;
        margin: 10px 0;
        text-transform: uppercase;
        border: none;
    }}
    .cover-title h2 {{
        font-size: 13pt;
        font-weight: normal;
        border: none;
        color: #333333;
    }}
    .cover-meta {{
        text-align: left;
        border: 1px solid #111111;
        padding: 16px 20px;
        margin-top: 24px;
        background: #f7f7f7;
    }}
    .qr-card {{
        display: flex;
        align-items: center;
        gap: 16px;
        border: 1px solid #111111;
        background: #ffffff;
        padding: 10px 14px;
        margin-top: 12px;
        text-align: left;
        page-break-inside: avoid;
    }}
    .qr-card img {{
        width: 92px;
        height: 92px;
        border: 1px solid #111111;
        padding: 3px;
        background: #ffffff;
        flex-shrink: 0;
    }}
    h1 {{
        font-size: 15pt;
        border-bottom: 2px solid #111111;
        padding-bottom: 4px;
        margin-top: 20px;
        page-break-after: avoid;
    }}
    h2 {{
        font-size: 12pt;
        margin-top: 14px;
        page-break-after: avoid;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 10px 0 14px 0;
        font-size: 9.2pt;
        page-break-inside: avoid;
    }}
    th, td {{
        border: 1px solid #111111;
        padding: 6px 8px;
        text-align: left;
        vertical-align: top;
    }}
    th {{
        background-color: #ebebeb;
        font-weight: bold;
    }}
    .diagram-box {{
        border: 1px solid #111111;
        padding: 10px 12px;
        margin: 12px 0;
        text-align: center;
        page-break-inside: avoid;
    }}
    .diagram-caption {{
        font-size: 9pt;
        font-style: italic;
        margin-top: 6px;
        color: #333333;
    }}
    .shot-grid {{
        display: flex;
        flex-wrap: wrap;
        gap: 12px;
        margin: 10px 0;
    }}
    .shot-card {{
        width: 100%;
        border: 1px solid #111111;
        padding: 8px;
        background: #fafafa;
        text-align: center;
        page-break-inside: avoid;
        margin-bottom: 10px;
    }}
    .shot-card img {{
        width: 100%;
        max-height: 280px;
        object-fit: contain;
        border: 1px solid #cccccc;
        background: #ffffff;
    }}
    code {{
        font-family: "Courier New", monospace;
        background: #f2f2f2;
        padding: 1px 4px;
        font-size: 8.8pt;
    }}
    pre {{
        font-family: "Courier New", monospace;
        background: #f5f5f5;
        border: 1px solid #111111;
        padding: 10px;
        font-size: 8.8pt;
        page-break-inside: avoid;
    }}
    .pill-green {{ display:inline-block; background:#15803d; color:#fff; padding:2px 7px; font-size:8.5pt; font-weight:bold; }}
    .pill-blue {{ display:inline-block; background:#1d4ed8; color:#fff; padding:2px 7px; font-size:8.5pt; font-weight:bold; }}
    .pill-red {{ display:inline-block; background:#b91c1c; color:#fff; padding:2px 7px; font-size:8.5pt; font-weight:bold; }}
    .page-break {{
        page-break-before: always;
    }}
</style>
</head>
<body>

<div class="cover">
    <div class="cover-top">
        Université des Sciences et de la Technologie d'Oran Mohamed Boudiaf (USTO-MB)<br>
        Faculté des Mathématiques et de l'Informatique — Département d'Informatique<br>
        Module : PFEL (Plateformes d'Enseignement en Ligne)
    </div>

    <div class="cover-title">
        <p style="font-size: 11.5pt; letter-spacing: 2px;">RAPPORT DE PROJET DE TRAVAUX PRATIQUES</p>
        <h1>EduSimple</h1>
        <h2>Conception et Développement d'une Plateforme de e-Learning Modulaire<br>
        (Gestion des Cours, Interactions Enseignant-Étudiant &amp; Suivi des Apprentissages)</h2>
    </div>

    <div class="cover-meta">
        <table>
            <tr><th style="width:35%;">Réalisé par</th><td><strong>{STUDENT_NAME}</strong></td></tr>
            <tr><th>Filière / Groupe</th><td>{STUDENT_GROUP}</td></tr>
            <tr><th>Architecture</th><td>Modulaire 3-tiers : Python FastAPI, SQLite (3NF), Google Flex CSS &amp; JS</td></tr>
            <tr><th>Dépôt GitHub</th><td><a href="{GITHUB_URL}" style="color:#111111;">{GITHUB_URL}</a></td></tr>
            <tr><th>Année Universitaire</th><td>2026 / 2027</td></tr>
        </table>
        <div class="qr-card">
            <img src="github_qr.svg" alt="QR Code GitHub"/>
            <div>
                <div style="font-weight:bold; font-size:10pt; margin-bottom:4px;">Code Source &amp; Dépôt GitHub</div>
                <div style="font-size:9.2pt; color:#333333;">Scannez ce QR Code pour accéder au dépôt officiel sur GitHub (<code>sirgio03/educationsite</code>) contenant l'ensemble du code source modulaire et la documentation.</div>
            </div>
        </div>
    </div>
</div>

<h1>1. Analyse des Besoins Fonctionnels et Non Fonctionnels</h1>
<p>
Ce projet porte sur la conception, la modélisation UML et le développement complet d'une plateforme web
de e-Learning nommée <strong>EduSimple</strong>. Elle facilite la gestion des cours, les interactions
pédagogiques entre enseignants et étudiants, ainsi que le suivi automatisé de la progression.
</p>

<h2>1.1 Besoins Fonctionnels (par Rôle)</h2>
<table>
    <thead>
        <tr><th>Code</th><th>Rôle</th><th>Fonctionnalité implémentée</th></tr>
    </thead>
    <tbody>
        <tr><td>BF-01</td><td>Tous</td><td>Authentification sécurisée par email/mot de passe avec jeton de session et séparation stricte des rôles (RBAC).</td></tr>
        <tr><td>BF-02</td><td>Étudiant</td><td>Consultation du catalogue des cours, inscription aux modules et lecture des leçons.</td></tr>
        <tr><td>BF-03</td><td>Étudiant</td><td>Passage des quiz de validation avec calcul automatique du pourcentage de progression et retour pédagogique personnalisé.</td></tr>
        <tr><td>BF-04</td><td>Étudiant</td><td>Dépôt de devoirs, demande de conseils sur le travail avant/après soumission et consultation des notes (/20).</td></tr>
        <tr><td>BF-05</td><td>Étudiant</td><td>Interaction avec l'enseignant via le forum et accès à un tuteur pédagogique contextualisé par cours.</td></tr>
        <tr><td>BF-06</td><td>Enseignant</td><td>Création manuelle ou génération automatique complète d'un cours (2 chapitres + quiz) et de leçons supplémentaires.</td></tr>
        <tr><td>BF-07</td><td>Enseignant</td><td>Gestion des étudiants (ajout, inscription à un module, consultation des moyennes et suivi global de la classe).</td></tr>
        <tr><td>BF-08</td><td>Enseignant</td><td>Publication de devoirs, correction avec note sur 20 et réponses officielles sur le forum.</td></tr>
        <tr><td>BF-09</td><td>Administrateur</td><td>Tableau de bord global (statistiques de la plateforme) et supervision des comptes utilisateurs et des cours.</td></tr>
    </tbody>
</table>

<h2>1.2 Besoins Non Fonctionnels</h2>
<table>
    <thead>
        <tr><th>Critère</th><th>Exigence technique</th></tr>
    </thead>
    <tbody>
        <tr><td>Sécurité &amp; RBAC</td><td>Hachage SHA-256 des mots de passe ; vérification serveur <code>require_roles(...)</code> renvoyant HTTP 403 en cas d'accès non autorisé.</td></tr>
        <tr><td>Modularité</td><td>Découpage du backend en modules clairs : <code>config.py</code>, <code>database.py</code>, <code>auth.py</code>, <code>ai_tutor.py</code>, <code>routes_courses.py</code>, <code>routes_interactions.py</code>, <code>app.py</code>.</td></tr>
        <tr><td>Ergonomie &amp; Charte</td><td>Mise en page responsive Google Flexbox avec icônes Material et thèmes dédiés : <span class="pill-green">Vert : Étudiant</span>, <span class="pill-blue">Bleu : Enseignant</span>, <span class="pill-red">Rouge : Admin</span>.</td></tr>
        <tr><td>Performance</td><td>Base SQLite locale sans serveur externe, temps de réponse instantané et empreinte mémoire minimale.</td></tr>
    </tbody>
</table>

<h1 class="page-break">2. Architecture Logicielle &amp; Stack Technologique</h1>

<h2>2.1 Technologies, Outils et Protocoles Utilisés</h2>
<table>
    <thead>
        <tr><th>Couche</th><th>Technologie / Outil</th><th>Rôle dans le projet</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>Backend</strong></td><td>Python 3.12 · FastAPI · Uvicorn</td><td>Serveur web asynchrone ASGI et exposition de l'API REST modulaire (<code>APIRouter</code>).</td></tr>
        <tr><td><strong>Validation</strong></td><td>Pydantic v2</td><td>Validation stricte des données JSON entrantes (requêtes login, cours, quiz, notes).</td></tr>
        <tr><td><strong>Base de Données</strong></td><td>SQLite 3 (<code>sqlite3</code>)</td><td>Stockage relationnel normalisé (3NF) avec contraintes <code>FOREIGN KEY</code> et <code>UNIQUE</code>.</td></tr>
        <tr><td><strong>Frontend</strong></td><td>HTML5 · CSS3 (Google Flexbox) · JS ES6</td><td>Interface légère sans framework lourd, appels réseau natifs via <code>fetch()</code>.</td></tr>
        <tr><td><strong>Design &amp; Icônes</strong></td><td>Google Fonts (Roboto) · Material Symbols</td><td>Typographie claire et icônes vectorielles sur tous les onglets et boutons.</td></tr>
        <tr><td><strong>Sécurité</strong></td><td>SHA-256 · Bearer Token (<code>secrets</code>)</td><td>Hachage des mots de passe et gestion des sessions authentifiées par rôle.</td></tr>
        <tr><td><strong>Module Agentique</strong></td><td>API REST LLM (<code>ai_tutor.py</code>)</td><td>Génération automatique de cours/leçons/quiz, conseils sur devoirs et tuteur pédagogique.</td></tr>
        <tr><td><strong>Tests &amp; Qualité</strong></td><td>Pytest · FastAPI <code>TestClient</code></td><td>Tests automatisés de bout en bout des endpoints et des droits d'accès RBAC.</td></tr>
    </tbody>
</table>

<h2>2.2 Schéma d'Architecture 3-Tiers</h2>
<div class="diagram-box">
    <svg width="620" height="175" viewBox="0 0 620 175" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="35" width="155" height="95" fill="#ffffff" stroke="#111" stroke-width="1.5"/>
        <text x="87" y="60" text-anchor="middle" font-weight="bold" font-size="11">1. CLIENT (Frontend)</text>
        <text x="87" y="78" text-anchor="middle" font-size="9.5">HTML5 / Google Flex CSS</text>
        <text x="87" y="94" text-anchor="middle" font-size="9.5">Material Icons + JS ES6</text>
        <text x="87" y="110" text-anchor="middle" font-size="9.5">Vert / Bleu / Rouge</text>

        <line x1="165" y1="82" x2="215" y2="82" stroke="#111" stroke-width="1.5"/>
        <polygon points="215,82 207,78 207,86" fill="#111"/>
        <text x="190" y="72" text-anchor="middle" font-size="8.5">HTTP/JSON</text>

        <rect x="215" y="16" width="195" height="134" fill="#f5f5f5" stroke="#111" stroke-width="1.5"/>
        <text x="312" y="38" text-anchor="middle" font-weight="bold" font-size="11">2. SERVEUR (FastAPI)</text>
        <text x="312" y="56" text-anchor="middle" font-size="9.5">app.py + config.py</text>
        <text x="312" y="72" text-anchor="middle" font-size="9.5">auth.py (Token &amp; RBAC)</text>
        <text x="312" y="88" text-anchor="middle" font-size="9.5">routes_courses.py</text>
        <text x="312" y="104" text-anchor="middle" font-size="9.5">routes_interactions.py</text>
        <text x="312" y="120" text-anchor="middle" font-size="9.5">ai_tutor.py (Agent)</text>

        <line x1="410" y1="82" x2="460" y2="82" stroke="#111" stroke-width="1.5"/>
        <polygon points="460,82 452,78 452,86" fill="#111"/>
        <text x="435" y="72" text-anchor="middle" font-size="8.5">SQL</text>

        <rect x="460" y="35" width="150" height="95" fill="#ffffff" stroke="#111" stroke-width="1.5"/>
        <text x="535" y="65" text-anchor="middle" font-weight="bold" font-size="11">3. DONNÉES</text>
        <text x="535" y="84" text-anchor="middle" font-size="9.5">database.py -&gt; SQLite</text>
        <text x="535" y="100" text-anchor="middle" font-size="9.5">8 Tables Normalisées 3NF</text>
    </svg>
    <div class="diagram-caption">Figure 1 : Architecture 3-tiers modulaire de la plateforme EduSimple.</div>
</div>

<h1 class="page-break">3. Conception UML Complète</h1>

<h2>3.1 Diagramme de Cas d'Utilisation (Acteurs Humains)</h2>
<div class="diagram-box">
    <svg width="620" height="275" viewBox="0 0 620 275" xmlns="http://www.w3.org/2000/svg">
        <rect x="135" y="10" width="350" height="255" fill="#ffffff" stroke="#111" stroke-width="1.5"/>
        <text x="310" y="28" text-anchor="middle" font-weight="bold" font-size="11.5">Système EduSimple</text>

        <ellipse cx="310" cy="56" rx="115" ry="15" fill="#f5f5f5" stroke="#111"/>
        <text x="310" y="60" text-anchor="middle" font-size="9.5">S'authentifier (Login / Logout)</text>

        <ellipse cx="310" cy="96" rx="140" ry="15" fill="#f0fdf4" stroke="#15803d"/>
        <text x="310" y="100" text-anchor="middle" font-size="9.5">S'inscrire, Lire Leçons &amp; Passer Quiz</text>

        <ellipse cx="310" cy="136" rx="145" ry="15" fill="#f0fdf4" stroke="#15803d"/>
        <text x="310" y="140" text-anchor="middle" font-size="9.5">Déposer Devoir, Conseils, Forum &amp; Tuteur</text>

        <ellipse cx="310" cy="180" rx="148" ry="15" fill="#eff6ff" stroke="#1d4ed8"/>
        <text x="310" y="184" text-anchor="middle" font-size="9.5">Générer Cours/Leçons/Quiz &amp; Gérer Élèves</text>

        <ellipse cx="310" cy="216" rx="135" ry="15" fill="#eff6ff" stroke="#1d4ed8"/>
        <text x="310" y="220" text-anchor="middle" font-size="9.5">Corriger Devoirs (/20) &amp; Répondre Forum</text>

        <ellipse cx="310" cy="248" rx="130" ry="13" fill="#fef2f2" stroke="#b91c1c"/>
        <text x="310" y="252" text-anchor="middle" font-size="9.2">Superviser Statistiques &amp; Utilisateurs</text>

        <!-- Stick figure 1: Etudiant (Left, Green) -->
        <g stroke="#15803d" stroke-width="1.8" fill="none">
            <circle cx="55" cy="92" r="10"/>
            <line x1="55" y1="102" x2="55" y2="132"/>
            <line x1="38" y1="112" x2="72" y2="112"/>
            <line x1="55" y1="132" x2="42" y2="152"/>
            <line x1="55" y1="132" x2="68" y2="152"/>
        </g>
        <text x="55" y="168" text-anchor="middle" font-weight="bold" font-size="10.5" fill="#15803d">Étudiant</text>
        <line x1="75" y1="112" x2="195" y2="56" stroke="#111" stroke-width="1"/>
        <line x1="75" y1="115" x2="170" y2="96" stroke="#15803d" stroke-width="1.2"/>
        <line x1="75" y1="118" x2="165" y2="136" stroke="#15803d" stroke-width="1.2"/>

        <!-- Stick figure 2: Enseignant (Right Top, Blue) -->
        <g stroke="#1d4ed8" stroke-width="1.8" fill="none">
            <circle cx="560" cy="112" r="10"/>
            <line x1="560" y1="122" x2="560" y2="152"/>
            <line x1="543" y1="132" x2="577" y2="132"/>
            <line x1="560" y1="152" x2="547" y2="172"/>
            <line x1="560" y1="152" x2="573" y2="172"/>
        </g>
        <text x="560" y="186" text-anchor="middle" font-weight="bold" font-size="10.5" fill="#1d4ed8">Enseignant</text>
        <line x1="540" y1="130" x2="425" y2="56" stroke="#111" stroke-width="1"/>
        <line x1="540" y1="138" x2="458" y2="180" stroke="#1d4ed8" stroke-width="1.2"/>
        <line x1="540" y1="145" x2="445" y2="216" stroke="#1d4ed8" stroke-width="1.2"/>

        <!-- Stick figure 3: Admin (Right Bottom, Red) -->
        <g stroke="#b91c1c" stroke-width="1.8" fill="none">
            <circle cx="560" cy="208" r="9"/>
            <line x1="560" y1="217" x2="560" y2="242"/>
            <line x1="545" y1="226" x2="575" y2="226"/>
            <line x1="560" y1="242" x2="549" y2="258"/>
            <line x1="560" y1="242" x2="571" y2="258"/>
        </g>
        <text x="560" y="271" text-anchor="middle" font-weight="bold" font-size="10" fill="#b91c1c">Admin</text>
        <line x1="542" y1="230" x2="440" y2="248" stroke="#b91c1c" stroke-width="1.2"/>
    </svg>
    <div class="diagram-caption">Figure 2 : Diagramme de Cas d'Utilisation avec acteurs humains (Étudiant, Enseignant, Administrateur).</div>
</div>

<h2>3.2 Diagramme de Classes / Modèle Relationnel avec Cardinalités (1..N, N..M)</h2>
<div class="diagram-box">
    <svg width="620" height="290" viewBox="0 0 620 290" xmlns="http://www.w3.org/2000/svg">
        <!-- Users -->
        <rect x="10" y="15" width="145" height="86" fill="#fff" stroke="#111"/>
        <rect x="10" y="15" width="145" height="20" fill="#e6e6e6" stroke="#111"/>
        <text x="82" y="29" text-anchor="middle" font-weight="bold" font-size="10.5">users</text>
        <text x="17" y="48" font-size="8.8">PK id : INT</text>
        <text x="17" y="61" font-size="8.8">nom, email (UNIQUE)</text>
        <text x="17" y="74" font-size="8.8">password_hash : TEXT</text>
        <text x="17" y="87" font-size="8.8">role (etud | ens | adm)</text>

        <!-- Courses -->
        <rect x="235" y="15" width="150" height="86" fill="#fff" stroke="#111"/>
        <rect x="235" y="15" width="150" height="20" fill="#e6e6e6" stroke="#111"/>
        <text x="310" y="29" text-anchor="middle" font-weight="bold" font-size="10.5">courses</text>
        <text x="242" y="48" font-size="8.8">PK id : INT</text>
        <text x="242" y="61" font-size="8.8">code (UNIQUE), titre</text>
        <text x="242" y="74" font-size="8.8">description : TEXT</text>
        <text x="242" y="87" font-size="8.8">FK teacher_id -&gt; users</text>

        <!-- Lessons -->
        <rect x="460" y="15" width="150" height="86" fill="#fff" stroke="#111"/>
        <rect x="460" y="15" width="150" height="20" fill="#e6e6e6" stroke="#111"/>
        <text x="535" y="29" text-anchor="middle" font-weight="bold" font-size="10.5">lessons</text>
        <text x="467" y="48" font-size="8.8">PK id, FK course_id</text>
        <text x="467" y="61" font-size="8.8">titre, contenu</text>
        <text x="467" y="74" font-size="8.8">quiz_question, opt A/B/C</text>
        <text x="467" y="87" font-size="8.8">quiz_correct : CHAR</text>

        <!-- Enrollments -->
        <rect x="10" y="170" width="145" height="80" fill="#f0fdf4" stroke="#15803d"/>
        <rect x="10" y="170" width="145" height="20" fill="#dcfce7" stroke="#15803d"/>
        <text x="82" y="184" text-anchor="middle" font-weight="bold" font-size="10.5">enrollments (N..M)</text>
        <text x="17" y="203" font-size="8.8">PK id : INT</text>
        <text x="17" y="216" font-size="8.8">FK student_id -&gt; users</text>
        <text x="17" y="229" font-size="8.8">FK course_id -&gt; courses</text>
        <text x="17" y="242" font-size="8.8">progression (0..100)</text>

        <!-- Assignments & Submissions -->
        <rect x="235" y="170" width="150" height="100" fill="#fff" stroke="#111"/>
        <rect x="235" y="170" width="150" height="20" fill="#e6e6e6" stroke="#111"/>
        <text x="310" y="184" text-anchor="middle" font-weight="bold" font-size="10">assignments / submissions</text>
        <text x="242" y="202" font-size="8.6">assignments(id, course_id,</text>
        <text x="242" y="214" font-size="8.6">titre, description, limite)</text>
        <line x1="235" y1="224" x2="385" y2="224" stroke="#999" stroke-dasharray="3,2"/>
        <text x="242" y="238" font-size="8.6">submissions(id, assign_id,</text>
        <text x="242" y="250" font-size="8.6">student_id, contenu, note)</text>
        <text x="242" y="262" font-size="8.4" fill="#444">(1 devoir -&gt; 0..N rendus)</text>

        <!-- Messages & Quiz Results -->
        <rect x="460" y="170" width="150" height="100" fill="#fff" stroke="#111"/>
        <rect x="460" y="170" width="150" height="20" fill="#e6e6e6" stroke="#111"/>
        <text x="535" y="184" text-anchor="middle" font-weight="bold" font-size="10">messages &amp; quiz_results</text>
        <text x="467" y="202" font-size="8.6">messages(id, course_id,</text>
        <text x="467" y="214" font-size="8.6">author_id, question, rep)</text>
        <line x1="460" y1="224" x2="610" y2="224" stroke="#999" stroke-dasharray="3,2"/>
        <text x="467" y="238" font-size="8.6">quiz_results(id, student_id,</text>
        <text x="467" y="250" font-size="8.6">lesson_id, score, reussi)</text>
        <text x="467" y="262" font-size="8.4" fill="#444">(1 leçon -&gt; 0..N résultats)</text>

        <!-- Relations with Cardinalities -->
        <line x1="155" y1="55" x2="235" y2="55" stroke="#111" stroke-width="1.2"/>
        <text x="166" y="48" font-size="9" font-weight="bold">1</text>
        <text x="218" y="48" font-size="9" font-weight="bold">0..*</text>
        <text x="195" y="68" text-anchor="middle" font-size="8" fill="#444">enseigne</text>

        <line x1="385" y1="55" x2="460" y2="55" stroke="#111" stroke-width="1.2"/>
        <text x="394" y="48" font-size="9" font-weight="bold">1</text>
        <text x="444" y="48" font-size="9" font-weight="bold">1..*</text>
        <text x="422" y="68" text-anchor="middle" font-size="8" fill="#444">contient</text>

        <line x1="82" y1="101" x2="82" y2="170" stroke="#15803d" stroke-width="1.2"/>
        <text x="90" y="116" font-size="9" font-weight="bold" fill="#15803d">1</text>
        <text x="90" y="162" font-size="9" font-weight="bold" fill="#15803d">0..N</text>

        <line x1="155" y1="195" x2="235" y2="90" stroke="#15803d" stroke-width="1.2" stroke-dasharray="4,2"/>
        <text x="164" y="185" font-size="9" font-weight="bold" fill="#15803d">0..M</text>
        <text x="220" y="106" font-size="9" font-weight="bold" fill="#15803d">1</text>

        <line x1="310" y1="101" x2="310" y2="170" stroke="#111" stroke-width="1.2"/>
        <text x="318" y="116" font-size="9" font-weight="bold">1</text>
        <text x="318" y="162" font-size="9" font-weight="bold">0..N</text>

        <line x1="535" y1="101" x2="535" y2="170" stroke="#111" stroke-width="1.2"/>
        <text x="543" y="116" font-size="9" font-weight="bold">1</text>
        <text x="543" y="162" font-size="9" font-weight="bold">0..N</text>
    </svg>
    <div class="diagram-caption">Figure 3 : Modèle relationnel normalisé (3NF) avec cardinalités UML (1, 0..*, 1..*, 0..N, N..M).</div>
</div>

<h2>3.3 Diagramme de Séquence UML (Validation d'un Quiz &amp; Retour Pédagogique)</h2>
<div class="diagram-box">
    <svg width="620" height="235" viewBox="0 0 620 235" xmlns="http://www.w3.org/2000/svg">
        <!-- Actor stick figure at top left -->
        <g stroke="#15803d" stroke-width="1.5" fill="none">
            <circle cx="55" cy="14" r="6"/>
            <line x1="55" y1="20" x2="55" y2="34"/>
            <line x1="45" y1="25" x2="65" y2="25"/>
            <line x1="55" y1="34" x2="48" y2="44"/>
            <line x1="55" y1="34" x2="62" y2="44"/>
        </g>
        <text x="55" y="56" text-anchor="middle" font-weight="bold" font-size="9.5" fill="#15803d">Étudiant</text>
        <line x1="55" y1="62" x2="55" y2="225" stroke="#15803d" stroke-dasharray="4,3"/>

        <rect x="160" y="20" width="110" height="28" fill="#f0f0f0" stroke="#111"/>
        <text x="215" y="38" text-anchor="middle" font-weight="bold" font-size="10">Interface (JS)</text>
        <line x1="215" y1="48" x2="215" y2="225" stroke="#111" stroke-dasharray="4,3"/>

        <rect x="330" y="20" width="110" height="28" fill="#f0f0f0" stroke="#111"/>
        <text x="385" y="38" text-anchor="middle" font-weight="bold" font-size="10">API FastAPI</text>
        <line x1="385" y1="48" x2="385" y2="225" stroke="#111" stroke-dasharray="4,3"/>

        <rect x="495" y="20" width="115" height="28" fill="#f0f0f0" stroke="#111"/>
        <text x="552" y="38" text-anchor="middle" font-weight="bold" font-size="10">SQLite &amp; Agent</text>
        <line x1="552" y1="48" x2="552" y2="225" stroke="#111" stroke-dasharray="4,3"/>

        <!-- Step 1 -->
        <line x1="55" y1="84" x2="215" y2="84" stroke="#111"/>
        <polygon points="215,84 207,80 207,88" fill="#111"/>
        <text x="135" y="78" text-anchor="middle" font-size="8.8">1. Choisit réponse (A/B/C)</text>

        <!-- Step 2 -->
        <line x1="215" y1="112" x2="385" y2="112" stroke="#111"/>
        <polygon points="385,112 377,108 377,116" fill="#111"/>
        <text x="300" y="106" text-anchor="middle" font-size="8.8">2. POST /api/lessons/id/quiz</text>

        <!-- Step 3 -->
        <line x1="385" y1="142" x2="552" y2="142" stroke="#111"/>
        <polygon points="552,142 544,138 544,146" fill="#111"/>
        <text x="468" y="136" text-anchor="middle" font-size="8.5">3. Maj progression &amp; feedback</text>

        <!-- Step 4 -->
        <line x1="552" y1="172" x2="385" y2="172" stroke="#111" stroke-dasharray="3,2"/>
        <polygon points="385,172 393,168 393,176" fill="#111"/>
        <text x="468" y="166" text-anchor="middle" font-size="8.5">4. Nouveau % + explication</text>

        <!-- Step 5 -->
        <line x1="385" y1="202" x2="55" y2="202" stroke="#15803d" stroke-dasharray="3,2"/>
        <polygon points="55,202 63,198 63,206" fill="#15803d"/>
        <text x="220" y="196" text-anchor="middle" font-size="8.8" fill="#15803d">5. Affiche progression (%) + retour pédagogique</text>
    </svg>
    <div class="diagram-caption">Figure 4 : Diagramme de séquence complet du passage de quiz et du retour pédagogique.</div>
</div>

<h1 class="page-break">4. Réalisation &amp; Captures d'Écran de la Plateforme</h1>
<p>
L'interface est conçue en <strong>Google Flexbox</strong> avec <strong>Material Icons</strong> et un code couleur immédiat
pour distinguer visuellement chaque rôle : <strong>Vert</strong> pour l'Étudiant, <strong>Bleu</strong> pour l'Enseignant
et <strong>Rouge</strong> pour l'Administrateur.
</p>

<div class="shot-card">
    <img src="screenshots/login.png" alt="Page de connexion EduSimple"/>
    <div class="diagram-caption">Capture 1 : Écran d'authentification avec accès rapide aux 3 rôles (Vert / Bleu / Rouge).</div>
</div>

<div class="shot-card">
    <img src="screenshots/student.png" alt="Espace Etudiant Vert"/>
    <div class="diagram-caption">Capture 2 : Portail Étudiant (Thème Vert) — Catalogue des cours, barres de progression et accès Tuteur.</div>
</div>

<div class="shot-card page-break">
    <img src="screenshots/teacher.png" alt="Espace Enseignant Bleu"/>
    <div class="diagram-caption">Capture 3 : Portail Enseignant (Thème Bleu) — Génération automatique de cours/quiz et gestion des modules.</div>
</div>

<div class="shot-card">
    <img src="screenshots/admin.png" alt="Espace Admin Rouge"/>
    <div class="diagram-caption">Capture 4 : Portail Administrateur (Thème Rouge) — Statistiques globales et annuaire complet des utilisateurs.</div>
</div>

<h1 class="page-break">5. Organisation du Code &amp; Validation par Tests</h1>

<h2>5.1 Structure Modulaire du Projet</h2>
<table>
    <thead><tr><th>Fichier</th><th>Responsabilité</th></tr></thead>
    <tbody>
        <tr><td><code>config.py</code></td><td>Chargement de la configuration environnementale et définition du prompt pédagogique système.</td></tr>
        <tr><td><code>database.py</code></td><td>Création des 8 tables SQLite avec contraintes d'intégrité et jeu de données initial.</td></tr>
        <tr><td><code>auth.py</code></td><td>Gestion des jetons de session et contrôle d'accès par rôle (<code>require_roles</code>).</td></tr>
        <tr><td><code>ai_tutor.py</code></td><td>Service agentique : génération structurée de cours/leçons/quiz, retours sur quiz, conseils sur devoirs et tuteur.</td></tr>
        <tr><td><code>routes_courses.py</code></td><td>Endpoints REST pour les cours, la génération de contenu, les leçons, les quiz et la progression.</td></tr>
        <tr><td><code>routes_interactions.py</code></td><td>Endpoints REST pour les devoirs, conseils, notations, forum, gestion des étudiants, admin et tuteur.</td></tr>
        <tr><td><code>app.py</code></td><td>Point d'entrée FastAPI assemblant les routeurs et servant l'interface statique.</td></tr>
        <tr><td><code>static/</code></td><td>Interface web Google Flex avec Material Icons (<code>index.html</code>, <code>style.css</code>, <code>script.js</code>).</td></tr>
    </tbody>
</table>

<h2>5.2 Résultats de la Suite de Tests Automatisés (Pytest)</h2>
<pre>
$ python -m pytest test_app.py -v
test_app.py::test_01_login_roles                                    PASSED [ 16%]
test_app.py::test_02_rbac_teacher_cannot_enroll                     PASSED [ 33%]
test_app.py::test_03_rbac_student_cannot_create_or_generate_course  PASSED [ 50%]
test_app.py::test_04_teacher_generate_course_and_lesson             PASSED [ 66%]
test_app.py::test_05_student_quiz_feedback_and_assignment_tips      PASSED [ 83%]
test_app.py::test_06_tutor_chat_and_admin_stats                     PASSED [100%]
============================== 6 passed ==============================
</pre>

<h1>6. Conclusion et Perspectives</h1>
<p>
La plateforme <strong>EduSimple</strong> répond intégralement aux 6 objectifs du module PFEL grâce à une architecture
modulaire propre, une conception UML complète (acteurs humains, cardinalités N..M, diagramme de séquence),
une séparation stricte des rôles avec identité visuelle dédiée (Vert Étudiant, Bleu Enseignant, Rouge Admin),
des fonctions agentiques directement intégrées à l'usage pédagogique et une validation complète par tests automatisés.
</p>

<div class="qr-card" style="background:#f7f7f7; margin-top:16px;">
    <img src="github_qr.svg" alt="QR Code GitHub"/>
    <div>
        <div style="font-weight:bold; font-size:10.5pt; margin-bottom:4px;">Code Source &amp; Dépôt GitHub Officiel</div>
        <div style="font-size:9.5pt; margin-bottom:4px;">Dépôt : <a href="{GITHUB_URL}" style="color:#111111; font-weight:bold;">{GITHUB_URL}</a></div>
        <div style="font-size:9pt; color:#333333;">Scannez ce QR Code avec votre smartphone pour consulter le code source modulaire complet, les instructions d'installation et les tests automatisés.</div>
    </div>
</div>

</body>
</html>
"""


def compile_pdf(html_content: str, html_name: str, pdf_name: str):
    html_path = os.path.join(BASE_DIR, html_name)
    pdf_path = os.path.join(BASE_DIR, pdf_name)

    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)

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
    compile_pdf(
        REPORT_HTML,
        "Rapport_PFEL_Siradj_Mounir_Lamri.html",
        "Rapport_PFEL_Siradj_Mounir_Lamri.pdf",
    )
    compile_pdf(
        REPORT_HTML,
        "Rapport_PFEL_EduSimple.html",
        "Rapport_PFEL_EduSimple.pdf",
    )
