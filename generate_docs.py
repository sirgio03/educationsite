import os
import subprocess

STUDENT_NAME = "Siradj Mounir Lamri"
STUDENT_GROUP = "Master 2 : Intelligence Artificielle et ses Applications (IAA) — Groupe 2"
SUPERVISOR_NAME = "Mme Fatima Bendella"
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
        margin: 1.6cm 1.6cm 1.8cm 1.6cm;
        @bottom-center {{
            content: "{STUDENT_NAME} — {STUDENT_GROUP} · USTO-MB PFEL   |   Page " counter(page) " / " counter(pages);
            font-family: Arial, Helvetica, sans-serif;
            font-size: 8.2pt;
            color: #444444;
        }}
    }}
    @page :first {{
        @bottom-center {{
            content: "";
        }}
    }}
    * {{
        box-sizing: border-box;
    }}
    body {{
        font-family: Arial, Helvetica, sans-serif;
        color: #111111;
        background: #ffffff;
        font-size: 9.8pt;
        line-height: 1.48;
        margin: 0;
        padding: 0;
    }}
    .cover {{
        text-align: center;
        border: 2px solid #111111;
        padding: 24px 26px;
        page-break-after: always;
        min-height: 92vh;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }}
    .cover-top {{
        font-size: 9.8pt;
        line-height: 1.45;
        border-bottom: 1.5px solid #111111;
        padding-bottom: 12px;
    }}
    .cover-top .rep {{
        font-size: 10.2pt;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 0.4px;
    }}
    .cover-title {{
        margin: 18px 0;
    }}
    .cover-badge {{
        display: inline-block;
        border: 1px solid #111111;
        padding: 4px 12px;
        font-size: 9pt;
        font-weight: bold;
        letter-spacing: 1.5px;
        margin-bottom: 10px;
        background: #f5f5f5;
    }}
    .cover-title h1 {{
        font-size: 28pt;
        margin: 8px 0 6px 0;
        text-transform: uppercase;
        border: none;
        letter-spacing: 1px;
    }}
    .cover-title h2 {{
        font-size: 12pt;
        font-weight: normal;
        border: none;
        color: #222222;
        line-height: 1.45;
        margin: 0;
    }}
    .cover-pills {{
        margin-top: 14px;
        display: flex;
        justify-content: center;
        gap: 10px;
    }}
    .cover-meta {{
        text-align: left;
        border: 1px solid #111111;
        padding: 12px 16px;
        background: #f8f8f8;
    }}
    .cover-meta table {{
        margin: 0;
        font-size: 9.2pt;
        background: #ffffff;
    }}
    .qr-card {{
        display: flex;
        align-items: center;
        gap: 14px;
        border: 1px solid #111111;
        background: #ffffff;
        padding: 9px 12px;
        margin-top: 10px;
        text-align: left;
        page-break-inside: avoid;
    }}
    .qr-card img {{
        width: 82px;
        height: 82px;
        border: 1px solid #111111;
        padding: 3px;
        background: #ffffff;
        flex-shrink: 0;
    }}
    h1 {{
        font-size: 14.5pt;
        border-bottom: 2px solid #111111;
        padding-bottom: 4px;
        margin-top: 16px;
        margin-bottom: 10px;
        page-break-after: avoid;
    }}
    h2 {{
        font-size: 11.4pt;
        margin-top: 13px;
        margin-bottom: 6px;
        page-break-after: avoid;
        color: #111111;
        border-left: 3px solid #111111;
        padding-left: 7px;
    }}
    h3 {{
        font-size: 10.2pt;
        margin-top: 10px;
        margin-bottom: 4px;
        page-break-after: avoid;
    }}
    p {{
        margin: 5px 0 8px 0;
        text-align: justify;
    }}
    ul, ol {{
        margin: 4px 0 8px 0;
        padding-left: 20px;
    }}
    li {{
        margin-bottom: 3px;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin: 8px 0 12px 0;
        font-size: 8.8pt;
        page-break-inside: avoid;
    }}
    th, td {{
        border: 1px solid #111111;
        padding: 5px 7px;
        text-align: left;
        vertical-align: top;
    }}
    th {{
        background-color: #ececec;
        font-weight: bold;
    }}
    .diagram-box {{
        border: 1px solid #111111;
        padding: 8px 10px;
        margin: 10px 0 12px 0;
        text-align: center;
        background: #ffffff;
        page-break-inside: avoid;
    }}
    .diagram-box svg {{
        width: 100%;
        height: auto;
        display: block;
        margin: 0 auto;
    }}
    .diagram-caption {{
        font-size: 8.6pt;
        font-style: italic;
        margin-top: 5px;
        color: #333333;
        text-align: center;
    }}
    .shot-card {{
        width: 100%;
        border: 1px solid #111111;
        padding: 7px 8px;
        background: #fafafa;
        text-align: center;
        page-break-inside: avoid;
        margin-bottom: 11px;
    }}
    .shot-card img {{
        width: 100%;
        max-height: 295px;
        object-fit: contain;
        border: 1px solid #cccccc;
        background: #ffffff;
    }}
    code {{
        font-family: "Courier New", monospace;
        background: #f2f2f2;
        padding: 1px 3px;
        font-size: 8.4pt;
    }}
    pre {{
        font-family: "Courier New", monospace;
        background: #f6f6f6;
        border: 1px solid #111111;
        padding: 8px 10px;
        font-size: 8.2pt;
        line-height: 1.38;
        page-break-inside: avoid;
        white-space: pre-wrap;
        margin: 6px 0 10px 0;
    }}
    .callout {{
        border: 1px solid #111111;
        background: #f9f9f9;
        padding: 9px 12px;
        margin: 8px 0 12px 0;
        page-break-inside: avoid;
    }}
    .mld-box {{
        border: 1px solid #111111;
        background: #fafafa;
        padding: 9px 12px;
        font-family: "Courier New", monospace;
        font-size: 8.4pt;
        line-height: 1.55;
        page-break-inside: avoid;
    }}
    .pill-green {{ display:inline-block; background:#15803d; color:#fff; padding:2px 8px; font-size:8.2pt; font-weight:bold; }}
    .pill-blue {{ display:inline-block; background:#1d4ed8; color:#fff; padding:2px 8px; font-size:8.2pt; font-weight:bold; }}
    .pill-red {{ display:inline-block; background:#b91c1c; color:#fff; padding:2px 8px; font-size:8.2pt; font-weight:bold; }}
    .pill-dark {{ display:inline-block; background:#111111; color:#fff; padding:2px 7px; font-size:8pt; font-weight:bold; }}
    .toc-row {{
        display: flex;
        justify-content: space-between;
        border-bottom: 1px dotted #aaaaaa;
        padding: 3px 0;
        font-size: 9.2pt;
    }}
    .toc-sub {{
        padding-left: 18px;
        font-size: 8.8pt;
        color: #222222;
    }}
    .page-break {{
        page-break-before: always;
    }}
</style>
</head>
<body>

<div class="cover">
    <div class="cover-top">
        <div class="rep">République Algérienne Démocratique et Populaire</div>
        <div>Ministère de l'Enseignement Supérieur et de la Recherche Scientifique</div>
        <div><strong>Université des Sciences et de la Technologie d'Oran Mohamed Boudiaf (USTO-MB)</strong></div>
        <div>Faculté des Mathématiques et de l'Informatique — Département d'Informatique</div>
        <div style="margin-top:4px;">Module : <strong>PFEL (Plateformes d'Enseignement en Ligne)</strong></div>
    </div>

    <div class="cover-title">
        <div class="cover-badge">RAPPORT DE PROJET DE TRAVAUX PRATIQUES</div>
        <h1>EduSimple</h1>
        <h2>Conception et Développement d'une Plateforme de e-Learning Modulaire<br>
        (Gestion des Cours, Interactions Enseignant-Étudiant &amp; Suivi des Apprentissages)</h2>
        <div class="cover-pills">
            <span class="pill-green">Espace Étudiant</span>
            <span class="pill-blue">Espace Enseignant</span>
            <span class="pill-red">Espace Administrateur</span>
        </div>
    </div>

    <div class="cover-meta">
        <table>
            <tr><th style="width:32%;">Réalisé par</th><td><strong>{STUDENT_NAME}</strong></td></tr>
            <tr><th>Filière / Niveau</th><td>{STUDENT_GROUP}</td></tr>
            <tr><th>Encadrante</th><td><strong>{SUPERVISOR_NAME}</strong></td></tr>
            <tr><th>Architecture Technique</th><td>Modulaire 3-tiers : Python FastAPI, SQLite (3NF), Google Flexbox &amp; Material Symbols</td></tr>
            <tr><th>Dépôt GitHub</th><td><a href="{GITHUB_URL}" style="color:#111111; font-weight:bold;">{GITHUB_URL}</a></td></tr>
            <tr><th>Année Universitaire</th><td>2026 / 2027</td></tr>
        </table>
        <div class="qr-card">
            <img src="github_qr.svg" alt="QR Code GitHub"/>
            <div>
                <div style="font-weight:bold; font-size:9.6pt; margin-bottom:3px;">Accès Rapide au Code Source (GitHub)</div>
                <div style="font-size:8.7pt; color:#333333;">Scannez ce QR Code pour consulter le dépôt officiel <code>sirgio03/educationsite</code> : backend modulaire FastAPI, interface web par rôle, suite de tests Pytest et documentation.</div>
            </div>
        </div>
    </div>
</div>

<h1>Résumé &amp; Abstract</h1>

<div class="callout">
    <h2 style="margin-top:0;">Résumé (Français)</h2>
    <p>
        Ce rapport présente l'analyse, la conception UML et la réalisation de la plateforme d'enseignement en ligne
        <strong>EduSimple</strong> dans le cadre du module <strong>PFEL</strong> (Master 2 Intelligence Artificielle et ses Applications,
        USTO-MB). L'objectif du projet est de proposer une application web légère, lisible et immédiatement déployable permettant
        de gérer les cours, de structurer les interactions entre enseignants et étudiants, et d'assurer un suivi précis des
        apprentissages. Le backend repose sur une architecture modulaire en <strong>Python FastAPI</strong> et une base de données
        relationnelle <strong>SQLite normalisée en 3ème Forme Normale (3NF)</strong> composée de 8 tables reliées par des clés
        étrangères strictes. Le contrôle d'accès par rôles (<strong>RBAC</strong>) isole strictement les privilèges entre
        <em>Étudiant</em>, <em>Enseignant</em> et <em>Administrateur</em>. Côté assistance pédagogique, un module agentique
        dédié (<code>ai_tutor.py</code>) permet aux enseignants de générer des cours complets avec quiz, et offre aux étudiants
        des retours personnalisés sur leurs quiz, des conseils sur leurs devoirs et un tuteur contextualisé, avec un mécanisme
        de repli déterministe hors-ligne. La plateforme a été validée par <strong>6 tests automatisés Pytest (100% réussis)</strong>
        et une campagne de tests fonctionnels et de sécurité.
    </p>
    <p style="margin-bottom:0;"><strong>Mots-clés :</strong> e-Learning, Plateforme Pédagogique, FastAPI, SQLite 3NF, RBAC, UML, Tuteur Pédagogique, Génération de Cours, Architecture Modulaire.</p>
</div>

<div class="callout">
    <h2 style="margin-top:0;">Abstract (English)</h2>
    <p>
        This report details the requirements analysis, UML modeling, and full-stack implementation of <strong>EduSimple</strong>,
        a modular e-Learning platform developed for the <strong>PFEL</strong> course (Master 2 Artificial Intelligence and its Applications,
        USTO-MB). Designed for clarity, low resource overhead, and strict pedagogical utility, the system streamlines course
        management, teacher-student interactions, and learning progress tracking. The backend is structured around modular
        <strong>Python FastAPI</strong> routers backed by a normalized <strong>3NF SQLite relational database</strong> with 8 tables
        and enforced referential integrity. Strict Role-Based Access Control (<strong>RBAC</strong>) partitions workflows and visual
        themes across Student (green), Teacher (blue), and Administrator (red) portals. An integrated pedagogical assistant module
        (<code>ai_tutor.py</code>) supports automated course and quiz generation for teachers, alongside contextualized quiz feedback,
        assignment tips, and a course-aware tutor for students, backed by deterministic offline fallbacks. End-to-end validation
        is confirmed through <strong>6 automated Pytest test cases (100% passed)</strong> as well as manual and security test matrices.
    </p>
    <p style="margin-bottom:0;"><strong>Keywords:</strong> e-Learning, LMS, FastAPI, SQLite 3NF, RBAC, UML, Pedagogical Assistant, Course Generation, Modular Architecture.</p>
</div>

<h1 class="page-break">Table des Matières &amp; Index des Figures</h1>

<h2>Table des Matières</h2>
<div class="toc-row"><span><strong>Résumé &amp; Abstract</strong></span><span>Introduction &amp; Synthèse</span></div>
<div class="toc-row"><span><strong>Introduction Générale</strong></span><span>Contexte, Problématique &amp; 6 Objectifs du TP</span></div>
<div class="toc-row"><span><strong>Chapitre 1 : Analyse des Besoins et Étude de l'Existant</strong></span><span>Analyse &amp; Spécifications</span></div>
<div class="toc-row toc-sub"><span>1.1 Étude de l'existant &amp; positionnement</span><span>Comparatif Solutions</span></div>
<div class="toc-row toc-sub"><span>1.2 Solution proposée &amp; fiche d'identité</span><span>Périmètre EduSimple</span></div>
<div class="toc-row toc-sub"><span>1.3 Besoins fonctionnels (BF-01 à BF-10)</span><span>Spécifications par Rôle</span></div>
<div class="toc-row toc-sub"><span>1.4 Besoins non fonctionnels</span><span>Sécurité, Modularité, Résilience</span></div>
<div class="toc-row"><span><strong>Chapitre 2 : Identification des Acteurs et Cas d'Utilisation</strong></span><span>Modélisation Fonctionnelle</span></div>
<div class="toc-row toc-sub"><span>2.1 Matrice des acteurs primaires et secondaires</span><span>Acteurs &amp; Responsabilités</span></div>
<div class="toc-row toc-sub"><span>2.2 Diagramme de cas d'utilisation UML</span><span>Figure 1</span></div>
<div class="toc-row toc-sub"><span>2.3 Descriptions textuelles des cas d'utilisation (CU-01, CU-02)</span><span>Scénarios &amp; Exceptions</span></div>
<div class="toc-row"><span><strong>Chapitre 3 : Conception UML et Architecture Logicielle</strong></span><span>Conception Détaillée</span></div>
<div class="toc-row toc-sub"><span>3.1 Architecture 3-tiers &amp; stack technologique</span><span>Figure 2</span></div>
<div class="toc-row toc-sub"><span>3.2 Diagramme de classes / modèle conceptuel</span><span>Figure 3</span></div>
<div class="toc-row toc-sub"><span>3.3 Diagrammes de séquence UML (Quiz &amp; Devoirs)</span><span>Figures 4 &amp; 5</span></div>
<div class="toc-row toc-sub"><span>3.4 Diagramme d'activité UML (Cycle de vie d'un devoir)</span><span>Figure 6</span></div>
<div class="toc-row"><span><strong>Chapitre 4 : Modèle Relationnel de Données (MLD &amp; 3NF)</strong></span><span>Base de Données</span></div>
<div class="toc-row toc-sub"><span>4.1 Justification de la 3ème Forme Normale (1NF, 2NF, 3NF)</span><span>Preuve Formelle</span></div>
<div class="toc-row toc-sub"><span>4.2 Schéma relationnel textuel complet</span><span>8 Relations</span></div>
<div class="toc-row toc-sub"><span>4.3 Dictionnaire des tables &amp; règles d'intégrité</span><span>Contraintes SQL &amp; Sécurité</span></div>
<div class="toc-row"><span><strong>Chapitre 5 : Réalisation, Interfaces, Sécurité et Difficultés</strong></span><span>Implémentation</span></div>
<div class="toc-row toc-sub"><span>5.1 Structure modulaire du code source</span><span>8 Modules</span></div>
<div class="toc-row toc-sub"><span>5.2 Présentation des interfaces réalisées</span><span>Captures 1 à 12</span></div>
<div class="toc-row toc-sub"><span>5.3 Mécanismes de sécurité implémentés</span><span>Extraits de Code Vérifiés</span></div>
<div class="toc-row toc-sub"><span>5.4 Difficultés rencontrées et solutions apportées</span><span>Bilan Technique</span></div>
<div class="toc-row"><span><strong>Chapitre 6 : Tests, Validation et Scénario de Démonstration</strong></span><span>Qualité &amp; Recette</span></div>
<div class="toc-row toc-sub"><span>6.1 Tests automatisés (Pytest &amp; TestClient)</span><span>Capture 13 (6/6 PASSED)</span></div>
<div class="toc-row toc-sub"><span>6.2 Matrice des tests fonctionnels manuels (T1 à T12)</span><span>Recette Complète</span></div>
<div class="toc-row toc-sub"><span>6.3 Matrice des tests de sécurité (S1 à S5)</span><span>Contrôle RBAC &amp; Validation</span></div>
<div class="toc-row toc-sub"><span>6.4 Scénario de démonstration en soutenance</span><span>Parcours 5 Étapes</span></div>
<div class="toc-row"><span><strong>Conclusion Générale, Limites et Perspectives</strong></span><span>Bilan &amp; Dépôt GitHub</span></div>
<div class="toc-row"><span><strong>Bibliographie et Webographie</strong></span><span>Références [1] à [8]</span></div>

<h2>Index des Figures et Captures</h2>
<table>
    <thead><tr><th style="width:22%;">Référence</th><th>Intitulé de la Figure ou Capture</th><th style="width:20%;">Chapitre</th></tr></thead>
    <tbody>
        <tr><td><strong>Figure 1</strong></td><td>Diagramme de cas d'utilisation UML global avec stéréotypes <code>«include»</code> et <code>«extend»</code></td><td>Chapitre 2</td></tr>
        <tr><td><strong>Figure 2</strong></td><td>Architecture logicielle 3-tiers modulaire de la plateforme EduSimple</td><td>Chapitre 3</td></tr>
        <tr><td><strong>Figure 3</strong></td><td>Diagramme de classes / entités SQLite avec cardinalités UML (<code>1</code>, <code>0..*</code>, <code>1..*</code>, <code>N..M</code>)</td><td>Chapitre 3</td></tr>
        <tr><td><strong>Figure 4</strong></td><td>Diagramme de séquence A : Passage d'un quiz, recalcul de progression et retour pédagogique</td><td>Chapitre 3</td></tr>
        <tr><td><strong>Figure 5</strong></td><td>Diagramme de séquence B : Conseils sur devoir, dépôt étudiant et notation sur 20</td><td>Chapitre 3</td></tr>
        <tr><td><strong>Figure 6</strong></td><td>Diagramme d'activité UML à 3 couloirs : Cycle de vie complet d'un devoir</td><td>Chapitre 3</td></tr>
        <tr><td><strong>Captures 1 – 7</strong></td><td>Authentification et 6 vues de l'espace Étudiant (Catalogue, Quiz, Progression, Devoirs, Forum, Tuteur)</td><td>Chapitre 5</td></tr>
        <tr><td><strong>Captures 8 – 12</strong></td><td>4 vues de l'espace Enseignant (Cours, Étudiants, Corrections, Suivi Classe) et vue Administrateur</td><td>Chapitre 5</td></tr>
        <tr><td><strong>Capture 13</strong></td><td>Exécution réelle de la suite automatisée Pytest (<code>6 passed in 15.69s</code>)</td><td>Chapitre 6</td></tr>
    </tbody>
</table>

<h1 class="page-break">Introduction Générale</h1>

<h2>Contexte du Projet</h2>
<p>
    La transformation numérique de l'enseignement supérieur repose aujourd'hui sur des Plateformes d'Enseignement en Ligne (PFEL / LMS)
    capables de centraliser les ressources pédagogiques, de fluidifier les échanges entre enseignants et apprenants et de mesurer
    objectivement l'avancement des étudiants. Toutefois, dans de nombreux contextes universitaires, l'adoption de systèmes trop
    complexes ou à l'inverse l'utilisation dispersée de fichiers PDF, d'e-mails et de messageries informelles nuit à la lisibilité
    du parcours pédagogique.
</p>

<h2>Problématique</h2>
<p>
    Comment concevoir et développer une plateforme de e-Learning à la fois <strong>légère, modulaire, sécurisée par rôles</strong>
    et <strong>facilement explicable</strong>, qui couvre l'ensemble du cycle pédagogique (création de cours, quiz de validation,
    rendus de devoirs notés sur 20, forum d'entraide et assistance intelligente ciblée) sans nécessiter d'infrastructure serveur lourde ?
</p>

<h2>Rappel des 6 Objectifs du Travail Pratique PFEL</h2>
<p>Le cahier des charges académique du module PFEL fixe six objectifs précis que <strong>EduSimple</strong> adresse intégralement :</p>
<ol>
    <li><strong>Analyser les besoins fonctionnels et non fonctionnels</strong> d'une plateforme de e-Learning adaptée au contexte universitaire.</li>
    <li><strong>Identifier les acteurs et les cas d'utilisation</strong> principaux et leurs interactions avec le système.</li>
    <li><strong>Élaborer les diagrammes UML nécessaires</strong> (cas d'utilisation, classes, séquence et activité).</li>
    <li><strong>Concevoir un modèle relationnel de données (MLD)</strong> normalisé en 3ème Forme Normale (3NF).</li>
    <li><strong>Développer une application web complète</strong> dotée d'une interface claire et adaptée à chaque rôle.</li>
    <li><strong>Tester et valider les fonctionnalités réalisées</strong> via des tests automatisés, fonctionnels et de sécurité.</li>
</ol>

<h2>Organisation du Rapport</h2>
<p>
    Ce document suit rigoureusement cette progression méthodologique : le <strong>Chapitre 1</strong> analyse l'existant et formalise
    les besoins ; le <strong>Chapitre 2</strong> modélise les acteurs et les cas d'utilisation ; le <strong>Chapitre 3</strong> présente
    l'architecture logicielle et l'ensemble des diagrammes UML ; le <strong>Chapitre 4</strong> justifie le schéma relationnel 3NF ;
    le <strong>Chapitre 5</strong> expose l'implémentation modulaire, les interfaces réalisées et les mécanismes de sécurité ; enfin,
    le <strong>Chapitre 6</strong> détaille la validation par Pytest et les matrices de tests avant de conclure sur les limites et perspectives.
</p>

<h1 class="page-break">Chapitre 1 : Analyse des Besoins et Étude de l'Existant</h1>

<h2>1.1 Étude de l'Existant et Positionnement</h2>
<p>
    Avant de fixer l'architecture d'EduSimple, une comparaison a été menée entre deux approches courantes : l'échange informel de
    supports (PDF par e-mail ou groupes de discussion) et le déploiement de plateformes généralistes massives comme Moodle.
</p>
<table>
    <thead>
        <tr>
            <th style="width:24%;">Critère d'évaluation</th>
            <th style="width:25%;">Gestion manuelle (Email / PDF)</th>
            <th style="width:25%;">LMS classique lourd (ex. Moodle)</th>
            <th style="width:26%;">Solution EduSimple (Notre approche)</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Installation &amp; Ressources</strong></td>
            <td>Aucune, mais outils dispersés</td>
            <td>Serveur Apache/PHP + MySQL lourd</td>
            <td>Légère : FastAPI + SQLite embarqué (&lt; 50 Mo RAM)</td>
        </tr>
        <tr>
            <td><strong>Séparation des Rôles (RBAC)</strong></td>
            <td>Inexistante</td>
            <td>Complexe (dizaines de permissions)</td>
            <td>Stricte et claire : Étudiant / Enseignant / Admin</td>
        </tr>
        <tr>
            <td><strong>Suivi Automatisé (Quiz)</strong></td>
            <td>Calcul manuel par l'enseignant</td>
            <td>Présent, configuration verbeuse</td>
            <td>Recalcul temps-réel de la progression (%)</td>
        </tr>
        <tr>
            <td><strong>Assistance Pédagogique</strong></td>
            <td>Aucune</td>
            <td>Via plugins externes payants</td>
            <td>Intégrée : génération cours, conseils TP, tuteur</td>
        </tr>
        <tr>
            <td><strong>Lisibilité Code &amp; Soutenance</strong></td>
            <td>Non applicable</td>
            <td>Base de code très volumineuse</td>
            <td>Architecture modulaire 7 fichiers Python + UI pure</td>
        </tr>
    </tbody>
</table>

<h2>1.2 Solution Proposée et Fiche d'Identité du Projet</h2>
<table>
    <thead>
        <tr><th style="width:30%;">Paramètre</th><th>Description Technique</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>Nom de la plateforme</strong></td><td><strong>EduSimple</strong> — Plateforme d'Enseignement en Ligne Modulaire</td></tr>
        <tr><td><strong>Public cible</strong></td><td>Étudiants, Enseignants et Administrateurs de département (Master 2)</td></tr>
        <tr><td><strong>Architecture logicielle</strong></td><td>API REST FastAPI modulaire (port local <code>8001</code>) + Frontend Google Flexbox / JS Vanilla</td></tr>
        <tr><td><strong>Base de données</strong></td><td>SQLite 3 (<code>elearning.db</code>), 8 tables normalisées en 3NF, intégrité référentielle activée</td></tr>
        <tr><td><strong>Validation automatisée</strong></td><td>Suite <code>pytest test_app.py -v</code> (6 scénarios critiques couvrant RBAC, quiz, devoirs et assistant)</td></tr>
        <tr><td><strong>Dépôt source officiel</strong></td><td><code>https://github.com/sirgio03/educationsite</code></td></tr>
    </tbody>
</table>

<h2>1.3 Besoins Fonctionnels Détaillés (par Rôle)</h2>
<table>
    <thead>
        <tr><th style="width:10%;">Code</th><th style="width:16%;">Rôle(s)</th><th>Exigence Fonctionnelle Implémentée</th></tr>
    </thead>
    <tbody>
        <tr><td><code>BF-01</code></td><td>Tous</td><td>Authentification par email et mot de passe avec création de jeton Bearer et bascule visuelle immédiate selon le rôle.</td></tr>
        <tr><td><code>BF-02</code></td><td>Étudiant</td><td>Consultation du catalogue des modules disponibles, inscription en un clic et visualisation du taux d'avancement.</td></tr>
        <tr><td><code>BF-03</code></td><td>Étudiant</td><td>Lecture des chapitres et passage des quiz QCM (A/B/C) avec calcul immédiat du pourcentage de progression et retour pédagogique ciblé.</td></tr>
        <tr><td><code>BF-04</code></td><td>Étudiant</td><td>Consultation des devoirs à rendre, demande de conseils méthodologiques sur un brouillon, dépôt du travail et suivi de la note (/20).</td></tr>
        <tr><td><code>BF-05</code></td><td>Étudiant</td><td>Publication de questions sur le forum d'un module et discussion en temps réel avec le tuteur pédagogique contextualisé par cours.</td></tr>
        <tr><td><code>BF-06</code></td><td>Enseignant</td><td>Création manuelle ou génération automatique complète d'un cours (titre, code, description, 2 chapitres et 2 quiz) et ajout de leçons.</td></tr>
        <tr><td><code>BF-07</code></td><td>Enseignant</td><td>Création de nouveaux comptes étudiants, inscription directe à un cours et visualisation de leurs moyennes (progression et notes).</td></tr>
        <tr><td><code>BF-08</code></td><td>Enseignant</td><td>Publication de devoirs avec date limite, consultation des rendus étudiants, attribution de notes sur 20 et commentaires de correction.</td></tr>
        <tr><td><code>BF-09</code></td><td>Enseignant</td><td>Réponse officielle aux questions des étudiants sur le forum et tableau de bord de suivi global de la classe.</td></tr>
        <tr><td><code>BF-10</code></td><td>Admin</td><td>Tableau de bord statistique global (effectifs étudiants, enseignants, cours, leçons, devoirs, messages) et annuaire complet des utilisateurs.</td></tr>
    </tbody>
</table>

<h2>1.4 Besoins Non Fonctionnels</h2>
<table>
    <thead>
        <tr><th style="width:24%;">Critère</th><th>Spécification et Choix Technique Retenu</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>Sécurité &amp; Cloisonnement RBAC</strong></td><td>Mots de passe hachés en SHA-256 ; contrôle serveur systématique par la dépendance FastAPI <code>require_roles(...)</code> renvoyant HTTP <code>403 Forbidden</code> sur toute tentative non autorisée.</td></tr>
        <tr><td><strong>Modularité &amp; Maintenabilité</strong></td><td>Découpage clair des responsabilités : <code>config.py</code>, <code>database.py</code>, <code>auth.py</code>, <code>ai_tutor.py</code>, <code>routes_courses.py</code>, <code>routes_interactions.py</code>, <code>app.py</code> et dossier <code>static/</code>.</td></tr>
        <tr><td><strong>Ergonomie &amp; Code Couleur</strong></td><td>Mise en page Google Flexbox avec typographie Roboto et Google Material Symbols Outlined : <span class="pill-green">Vert : Étudiant</span>, <span class="pill-blue">Bleu : Enseignant</span>, <span class="pill-red">Rouge : Admin</span>.</td></tr>
        <tr><td><strong>Sobriété &amp; Performance</strong></td><td>Zéro dépendance à un SGBD externe ou à un framework frontend lourd ; exécution fluide sur poste standard (Dual-Core / 8 Go RAM).</td></tr>
        <tr><td><strong>Résilience (Mode Hors-Ligne)</strong></td><td>Le module <code>ai_tutor.py</code> intègre un mécanisme de repli déterministe si la clé API est absente ou si le réseau est coupé, garantissant la continuité de service.</td></tr>
    </tbody>
</table>

<h1 class="page-break">Chapitre 2 : Identification des Acteurs et Cas d'Utilisation</h1>

<h2>2.1 Matrice des Acteurs Primaires et Secondaires</h2>
<table>
    <thead>
        <tr><th style="width:22%;">Acteur</th><th style="width:16%;">Catégorie</th><th>Rôle et Périmètre d'Action dans EduSimple</th></tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Étudiant</strong></td>
            <td>Primaire (Humain)</td>
            <td>Apprenant inscrit sur la plateforme. Consulte les cours, passe les quiz, dépose ses devoirs, demande des conseils, échange sur le forum et interroge le tuteur pédagogique.</td>
        </tr>
        <tr>
            <td><strong>Enseignant</strong></td>
            <td>Primaire (Humain)</td>
            <td>Concepteur pédagogique. Crée ou génère automatiquement des cours et chapitres, inscrit et suit ses étudiants, publie et note les devoirs (/20) et répond sur le forum.</td>
        </tr>
        <tr>
            <td><strong>Administrateur</strong></td>
            <td>Primaire (Humain)</td>
            <td>Responsable de supervision. Accède aux indicateurs globaux d'activité, gère la visibilité complète de l'annuaire et contrôle les ressources pédagogiques.</td>
        </tr>
        <tr>
            <td><strong>Service Pédagogique IA</strong></td>
            <td>Secondaire (Système)</td>
            <td>Module serveur <code>ai_tutor.py</code> sollicité par les routes API pour structurer de nouveaux cours/leçons, formuler des retours sur quiz, donner des conseils de TP et répondre dans le chat tuteur.</td>
        </tr>
    </tbody>
</table>

<h2>2.2 Diagramme de Cas d'Utilisation UML</h2>
<div class="diagram-box">
    <svg viewBox="0 0 680 340" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <marker id="arrow-open" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 1 1 L 9 5 L 1 9" fill="none" stroke="#333333" stroke-width="1.5"/>
            </marker>
        </defs>

        <rect x="135" y="10" width="380" height="320" fill="#ffffff" stroke="#111111" stroke-width="1.6"/>
        <text x="325" y="28" text-anchor="middle" font-weight="bold" font-size="11.5">Système EduSimple</text>

        <ellipse cx="325" cy="56" rx="115" ry="15" fill="#f4f4f4" stroke="#111111"/>
        <text x="325" y="60" text-anchor="middle" font-size="9.3">S'authentifier (Login / Bearer)</text>

        <ellipse cx="290" cy="102" rx="125" ry="16" fill="#f0fdf4" stroke="#15803d"/>
        <text x="290" y="106" text-anchor="middle" font-size="9">S'inscrire, Lire Leçons &amp; Passer Quiz</text>

        <ellipse cx="290" cy="146" rx="125" ry="16" fill="#f0fdf4" stroke="#15803d"/>
        <text x="290" y="150" text-anchor="middle" font-size="9">Déposer Devoir, Forum &amp; Tuteur</text>

        <ellipse cx="435" cy="124" rx="70" ry="15" fill="#fefce8" stroke="#a16207"/>
        <text x="435" y="128" text-anchor="middle" font-size="8.4">Retour IA &amp; Conseils</text>

        <ellipse cx="325" cy="198" rx="150" ry="16" fill="#eff6ff" stroke="#1d4ed8"/>
        <text x="325" y="202" text-anchor="middle" font-size="9">Créer / Générer Cours, Leçons &amp; Étudiants</text>

        <ellipse cx="325" cy="242" rx="145" ry="16" fill="#eff6ff" stroke="#1d4ed8"/>
        <text x="325" y="246" text-anchor="middle" font-size="9">Noter Devoirs (/20), Suivi Classe &amp; Forum</text>

        <ellipse cx="325" cy="292" rx="135" ry="16" fill="#fef2f2" stroke="#b91c1c"/>
        <text x="325" y="296" text-anchor="middle" font-size="9">Superviser Statistiques &amp; Utilisateurs</text>

        <line x1="255" y1="86" x2="275" y2="69" stroke="#333333" stroke-width="1" stroke-dasharray="4,3" marker-end="url(#arrow-open)"/>
        <text x="208" y="79" font-size="7.8" fill="#333333">«include»</text>

        <line x1="396" y1="112" x2="386" y2="107" stroke="#a16207" stroke-width="1" stroke-dasharray="4,3" marker-end="url(#arrow-open)"/>
        <text x="445" y="96" text-anchor="middle" font-size="7.8" fill="#a16207">«extend»</text>

        <line x1="396" y1="136" x2="386" y2="141" stroke="#a16207" stroke-width="1" stroke-dasharray="4,3" marker-end="url(#arrow-open)"/>

        <g stroke="#15803d" stroke-width="1.8" fill="none">
            <circle cx="52" cy="96" r="10"/>
            <line x1="52" y1="106" x2="52" y2="136"/>
            <line x1="35" y1="116" x2="69" y2="116"/>
            <line x1="52" y1="136" x2="39" y2="156"/>
            <line x1="52" y1="136" x2="65" y2="156"/>
        </g>
        <text x="52" y="172" text-anchor="middle" font-weight="bold" font-size="10" fill="#15803d">Étudiant</text>
        <line x1="72" y1="114" x2="210" y2="56" stroke="#111111" stroke-width="1"/>
        <line x1="72" y1="118" x2="165" y2="102" stroke="#15803d" stroke-width="1.2"/>
        <line x1="72" y1="122" x2="165" y2="146" stroke="#15803d" stroke-width="1.2"/>

        <g stroke="#1d4ed8" stroke-width="1.8" fill="none">
            <circle cx="52" cy="202" r="10"/>
            <line x1="52" y1="212" x2="52" y2="242"/>
            <line x1="35" y1="222" x2="69" y2="222"/>
            <line x1="52" y1="242" x2="39" y2="262"/>
            <line x1="52" y1="242" x2="65" y2="262"/>
        </g>
        <text x="52" y="278" text-anchor="middle" font-weight="bold" font-size="10" fill="#1d4ed8">Enseignant</text>
        <line x1="72" y1="216" x2="175" y2="198" stroke="#1d4ed8" stroke-width="1.2"/>
        <line x1="72" y1="224" x2="180" y2="242" stroke="#1d4ed8" stroke-width="1.2"/>

        <g stroke="#b91c1c" stroke-width="1.8" fill="none">
            <circle cx="605" cy="264" r="9"/>
            <line x1="605" y1="273" x2="605" y2="298"/>
            <line x1="590" y1="282" x2="620" y2="282"/>
            <line x1="605" y1="298" x2="594" y2="314"/>
            <line x1="605" y1="298" x2="616" y2="314"/>
        </g>
        <text x="605" y="328" text-anchor="middle" font-weight="bold" font-size="10" fill="#b91c1c">Admin</text>
        <line x1="585" y1="288" x2="460" y2="292" stroke="#b91c1c" stroke-width="1.2"/>

        <rect x="545" y="135" width="122" height="58" fill="#f8f8f8" stroke="#111111" stroke-width="1.4"/>
        <text x="606" y="154" text-anchor="middle" font-size="8.5" fill="#444444">«system»</text>
        <text x="606" y="170" text-anchor="middle" font-weight="bold" font-size="9.5">Service IA</text>
        <text x="606" y="184" text-anchor="middle" font-size="8">(ai_tutor.py)</text>
        <line x1="545" y1="152" x2="505" y2="124" stroke="#111111" stroke-width="1.1"/>
        <line x1="545" y1="175" x2="475" y2="198" stroke="#111111" stroke-width="1.1"/>
    </svg>
    <div class="diagram-caption">Figure 1 : Diagramme de cas d'utilisation UML global (acteurs primaires humains, acteur système secondaire et relations «include» / «extend»).</div>
</div>

<h2>2.3 Descriptions Textuelles Détaillées de Cas d'Utilisation Clés</h2>

<table>
    <thead>
        <tr><th colspan="2">CU-01 : Passer un quiz de leçon et mettre à jour la progression</th></tr>
    </thead>
    <tbody>
        <tr><td style="width:24%;"><strong>Acteur Principal</strong></td><td>Étudiant (rôle <code>etudiant</code> vérifié par <code>require_roles(["etudiant"])</code>).</td></tr>
        <tr><td><strong>Acteur Secondaire</strong></td><td>Service IA (<code>ai_tutor.generate_quiz_feedback</code>).</td></tr>
        <tr><td><strong>Pré-conditions</strong></td><td>L'étudiant est authentifié et consulte les leçons d'un cours existant (la bonne réponse <code>quiz_correct</code> a été retirée côté serveur lors de la lecture).</td></tr>
        <tr><td><strong>Scénario Nominal</strong></td><td>
            1. L'étudiant lit le contenu du chapitre et sélectionne une option (A, B ou C).<br>
            2. Il clique sur <em>Valider ma réponse</em> ; le frontend envoie <code>POST /api/lessons/{{id}}/quiz</code>.<br>
            3. Le serveur compare le choix à <code>quiz_correct</code> et enregistre le résultat (<code>score = 100</code> ou <code>0</code>) dans <code>quiz_results</code>.<br>
            4. Le système s'assure de l'existence de l'inscription (<code>INSERT OR IGNORE INTO enrollments</code>) puis recalcule <code>progression = int((quiz_reussis_distincts / total_lecons) * 100)</code>.<br>
            5. Le module <code>ai_tutor.py</code> génère un retour pédagogique ciblé sans révéler brutalement sans explication.<br>
            6. L'interface affiche le badge <code>REUSSI</code> / <code>A REVOIR</code>, le nouveau pourcentage et le conseil.
        </td></tr>
        <tr><td><strong>Scénario Alternatif</strong></td><td>Si le service LLM externe est inaccessible ou sans clé API, un retour pédagogique déterministe adapté au résultat est renvoyé instantanément.</td></tr>
        <tr><td><strong>Exceptions</strong></td><td>HTTP <code>403 Forbidden</code> si un enseignant ou administrateur tente de soumettre un quiz ; HTTP <code>404</code> si <code>lesson_id</code> est inexistant.</td></tr>
        <tr><td><strong>Post-conditions</strong></td><td>Une nouvelle ligne est persistée dans <code>quiz_results</code> et <code>enrollments.progression</code> reflète l'état réel de maîtrise du module.</td></tr>
    </tbody>
</table>

<table>
    <thead>
        <tr><th colspan="2">CU-02 : Générer automatiquement un cours et corriger un devoir (/20)</th></tr>
    </thead>
    <tbody>
        <tr><td style="width:24%;"><strong>Acteur Principal</strong></td><td>Enseignant (ou Administrateur autorisé).</td></tr>
        <tr><td><strong>Acteur Secondaire</strong></td><td>Service IA (<code>ai_tutor.generate_course_with_lessons</code>).</td></tr>
        <tr><td><strong>Pré-conditions</strong></td><td>L'enseignant est authentifié via jeton Bearer valide.</td></tr>
        <tr><td><strong>Scénario Nominal</strong></td><td>
            1. L'enseignant saisit un thème (ex. <em>Sécurité des Réseaux</em>) et soumet <code>POST /api/courses/generate</code>.<br>
            2. Le serveur génère une structure JSON (code unique, titre, description, 2 chapitres avec QCM et corrigé).<br>
            3. Le cours et ses leçons sont insérés en base SQLite et affichés immédiatement dans l'espace Enseignant.<br>
            4. Pour un devoir publié, l'enseignant clique sur <em>Voir et noter les soumissions</em>, attribue une note sur 20 et un commentaire, puis valide (<code>POST /api/submissions/{{id}}/grade</code>).
        </td></tr>
        <tr><td><strong>Scénario Alternatif</strong></td><td>Si le thème généré produit un code de cours déjà utilisé, le serveur ajoute automatiquement un suffixe numérique unique (<code>-1</code>, <code>-2</code>...) avant l'insertion SQL.</td></tr>
        <tr><td><strong>Exceptions</strong></td><td>HTTP <code>400 Bad Request</code> si le sujet est vide ou si la note saisie sort de l'intervalle <code>[0, 20]</code> ; HTTP <code>403 Forbidden</code> pour un étudiant.</td></tr>
        <tr><td><strong>Post-conditions</strong></td><td>Le cours est immédiatement visible dans le catalogue étudiant et la note corrigée s'affiche dans l'onglet <em>Mes Devoirs</em> de l'apprenant concerné.</td></tr>
    </tbody>
</table>

<h1 class="page-break">Chapitre 3 : Conception UML et Architecture Logicielle</h1>

<h2>3.1 Architecture Logicielle 3-Tiers &amp; Stack Technologique</h2>
<table>
    <thead>
        <tr><th style="width:20%;">Couche</th><th style="width:28%;">Technologie / Outil</th><th>Rôle Exact dans EduSimple</th></tr>
    </thead>
    <tbody>
        <tr><td><strong>Présentation</strong></td><td>HTML5 · CSS3 (Google Flexbox) · JS ES6</td><td>Interface monopage légère par rôle, communication asynchrone JSON via <code>fetch()</code>.</td></tr>
        <tr><td><strong>Design &amp; Icônes</strong></td><td>Google Fonts (Roboto) · Material Symbols</td><td>Typographie unifiée et iconographie vectorielle sur la barre de navigation et les actions.</td></tr>
        <tr><td><strong>Serveur API</strong></td><td>Python 3.12 · FastAPI · Uvicorn</td><td>Routeurs modulaires (<code>APIRouter</code>), injection de dépendances RBAC et service des fichiers statiques.</td></tr>
        <tr><td><strong>Validation</strong></td><td>Pydantic v2 (<code>BaseModel</code>)</td><td>Typage strict des payloads entrants (login, création de cours/leçons, soumission, notation).</td></tr>
        <tr><td><strong>Persistance</strong></td><td>SQLite 3 (<code>sqlite3</code>)</td><td>Base relationnelle 3NF (<code>elearning.db</code>) avec <code>PRAGMA foreign_keys = ON</code> activé à chaque connexion.</td></tr>
        <tr><td><strong>Module Agentique</strong></td><td><code>ai_tutor.py</code> (API REST LLM + Fallback)</td><td>Génération JSON structurée de cours/quiz, conseils personnalisés sur brouillon et tuteur de cours.</td></tr>
        <tr><td><strong>Qualité</strong></td><td>Pytest · FastAPI <code>TestClient</code></td><td>Suite automatisée vérifiant authentification, RBAC, génération, quiz, conseils et statistiques.</td></tr>
    </tbody>
</table>

<div class="diagram-box">
    <svg viewBox="0 0 660 170" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="30" width="165" height="105" fill="#ffffff" stroke="#111111" stroke-width="1.5"/>
        <text x="92" y="54" text-anchor="middle" font-weight="bold" font-size="10.8">1. CLIENT (Frontend)</text>
        <text x="92" y="74" text-anchor="middle" font-size="9">index.html + style.css</text>
        <text x="92" y="90" text-anchor="middle" font-size="9">Google Flexbox + Icons</text>
        <text x="92" y="106" text-anchor="middle" font-size="9">script.js (Fetch + Token)</text>
        <text x="92" y="122" text-anchor="middle" font-size="8.5" fill="#15803d">Vert / Bleu / Rouge</text>

        <line x1="175" y1="82" x2="225" y2="82" stroke="#111111" stroke-width="1.5"/>
        <polygon points="225,82 217,78 217,86" fill="#111111"/>
        <text x="200" y="72" text-anchor="middle" font-size="8.3">HTTP/JSON</text>

        <rect x="225" y="14" width="210" height="140" fill="#f5f5f5" stroke="#111111" stroke-width="1.5"/>
        <text x="330" y="35" text-anchor="middle" font-weight="bold" font-size="10.8">2. SERVEUR (FastAPI)</text>
        <text x="330" y="53" text-anchor="middle" font-size="9">app.py + config.py (.env)</text>
        <text x="330" y="69" text-anchor="middle" font-size="9">auth.py (SESSIONS &amp; RBAC)</text>
        <text x="330" y="85" text-anchor="middle" font-size="9">routes_courses.py (/courses, /quiz)</text>
        <text x="330" y="101" text-anchor="middle" font-size="9">routes_interactions.py (/assignments)</text>
        <text x="330" y="117" text-anchor="middle" font-size="9">ai_tutor.py (Assistant + Fallback)</text>
        <text x="330" y="138" text-anchor="middle" font-size="8.2" fill="#444444">Port 8001 · ASGI Uvicorn</text>

        <line x1="435" y1="82" x2="485" y2="82" stroke="#111111" stroke-width="1.5"/>
        <polygon points="485,82 477,78 477,86" fill="#111111"/>
        <text x="460" y="72" text-anchor="middle" font-size="8.3">SQL / FK</text>

        <rect x="485" y="30" width="165" height="105" fill="#ffffff" stroke="#111111" stroke-width="1.5"/>
        <text x="567" y="56" text-anchor="middle" font-weight="bold" font-size="10.8">3. DONNÉES (SQLite)</text>
        <text x="567" y="76" text-anchor="middle" font-size="9">database.py (init &amp; seed)</text>
        <text x="567" y="92" text-anchor="middle" font-size="9">elearning.db</text>
        <text x="567" y="108" text-anchor="middle" font-size="9">8 Tables Normalisées 3NF</text>
        <text x="567" y="123" text-anchor="middle" font-size="8.2" fill="#444444">ON DELETE CASCADE</text>
    </svg>
    <div class="diagram-caption">Figure 2 : Architecture 3-tiers modulaire de la plateforme EduSimple.</div>
</div>

<h2>3.2 Diagramme de Classes / Entités et Cardinalités</h2>
<div class="diagram-box">
    <svg viewBox="0 0 660 285" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="12" width="160" height="88" fill="#ffffff" stroke="#111111"/>
        <rect x="10" y="12" width="160" height="20" fill="#e6e6e6" stroke="#111111"/>
        <text x="90" y="26" text-anchor="middle" font-weight="bold" font-size="10">users</text>
        <text x="17" y="45" font-size="8.6">+ id : INT (PK)</text>
        <text x="17" y="58" font-size="8.6">+ nom : TEXT</text>
        <text x="17" y="71" font-size="8.6">+ email : TEXT (UNIQUE)</text>
        <text x="17" y="84" font-size="8.6">+ password_hash, role</text>

        <rect x="250" y="12" width="165" height="88" fill="#ffffff" stroke="#111111"/>
        <rect x="250" y="12" width="165" height="20" fill="#e6e6e6" stroke="#111111"/>
        <text x="332" y="26" text-anchor="middle" font-weight="bold" font-size="10">courses</text>
        <text x="257" y="45" font-size="8.6">+ id : INT (PK)</text>
        <text x="257" y="58" font-size="8.6">+ code : TEXT (UNIQUE)</text>
        <text x="257" y="71" font-size="8.6">+ titre, description</text>
        <text x="257" y="84" font-size="8.6"># teacher_id -&gt; users.id</text>

        <rect x="490" y="12" width="160" height="88" fill="#ffffff" stroke="#111111"/>
        <rect x="490" y="12" width="160" height="20" fill="#e6e6e6" stroke="#111111"/>
        <text x="570" y="26" text-anchor="middle" font-weight="bold" font-size="10">lessons</text>
        <text x="497" y="45" font-size="8.6">+ id : INT (PK), # course_id</text>
        <text x="497" y="58" font-size="8.6">+ titre, contenu</text>
        <text x="497" y="71" font-size="8.6">+ quiz_question, opt A/B/C</text>
        <text x="497" y="84" font-size="8.6">+ quiz_correct : TEXT</text>

        <rect x="10" y="168" width="160" height="92" fill="#f0fdf4" stroke="#15803d"/>
        <rect x="10" y="168" width="160" height="20" fill="#dcfce7" stroke="#15803d"/>
        <text x="90" y="182" text-anchor="middle" font-weight="bold" font-size="10">enrollments (N..M)</text>
        <text x="17" y="201" font-size="8.6">+ id : INT (PK)</text>
        <text x="17" y="214" font-size="8.6"># student_id -&gt; users.id</text>
        <text x="17" y="227" font-size="8.6"># course_id -&gt; courses.id</text>
        <text x="17" y="240" font-size="8.6">+ progression : INT (0..100)</text>
        <text x="17" y="253" font-size="8" fill="#15803d">UNIQUE(student_id, course_id)</text>

        <rect x="250" y="168" width="165" height="104" fill="#ffffff" stroke="#111111"/>
        <rect x="250" y="168" width="165" height="20" fill="#e6e6e6" stroke="#111111"/>
        <text x="332" y="182" text-anchor="middle" font-weight="bold" font-size="9.6">assignments / submissions</text>
        <text x="257" y="200" font-size="8.3">assignments(id, #course_id,</text>
        <text x="257" y="212" font-size="8.3">titre, description, date_limite)</text>
        <line x1="250" y1="221" x2="415" y2="221" stroke="#888888" stroke-dasharray="3,2"/>
        <text x="257" y="235" font-size="8.3">submissions(id, #assignment_id,</text>
        <text x="257" y="247" font-size="8.3">#student_id, contenu, note, comm.)</text>
        <text x="257" y="261" font-size="8" fill="#444444">(1 devoir -&gt; 0..N rendus)</text>

        <rect x="490" y="168" width="160" height="104" fill="#ffffff" stroke="#111111"/>
        <rect x="490" y="168" width="160" height="20" fill="#e6e6e6" stroke="#111111"/>
        <text x="570" y="182" text-anchor="middle" font-weight="bold" font-size="9.6">messages &amp; quiz_results</text>
        <text x="497" y="200" font-size="8.3">messages(id, #course_id,</text>
        <text x="497" y="212" font-size="8.3">#author_id, question, reponse)</text>
        <line x1="490" y1="221" x2="650" y2="221" stroke="#888888" stroke-dasharray="3,2"/>
        <text x="497" y="235" font-size="8.3">quiz_results(id, #student_id,</text>
        <text x="497" y="247" font-size="8.3">#lesson_id, score, reussi)</text>
        <text x="497" y="261" font-size="8" fill="#444444">(1 leçon -&gt; 0..N résultats)</text>

        <line x1="170" y1="54" x2="250" y2="54" stroke="#111111" stroke-width="1.2"/>
        <text x="180" y="47" font-size="8.8" font-weight="bold">1</text>
        <text x="230" y="47" font-size="8.8" font-weight="bold">0..*</text>
        <text x="210" y="67" text-anchor="middle" font-size="7.8" fill="#444444">enseigne</text>

        <line x1="415" y1="54" x2="490" y2="54" stroke="#111111" stroke-width="1.2"/>
        <text x="424" y="47" font-size="8.8" font-weight="bold">1</text>
        <text x="472" y="47" font-size="8.8" font-weight="bold">1..*</text>
        <text x="452" y="67" text-anchor="middle" font-size="7.8" fill="#444444">contient</text>

        <line x1="90" y1="100" x2="90" y2="168" stroke="#15803d" stroke-width="1.2"/>
        <text x="97" y="114" font-size="8.8" font-weight="bold" fill="#15803d">1</text>
        <text x="97" y="160" font-size="8.8" font-weight="bold" fill="#15803d">0..N</text>

        <line x1="170" y1="192" x2="250" y2="86" stroke="#15803d" stroke-width="1.2" stroke-dasharray="4,2"/>
        <text x="178" y="180" font-size="8.8" font-weight="bold" fill="#15803d">0..M</text>
        <text x="234" y="102" font-size="8.8" font-weight="bold" fill="#15803d">1</text>

        <line x1="332" y1="100" x2="332" y2="168" stroke="#111111" stroke-width="1.2"/>
        <text x="339" y="114" font-size="8.8" font-weight="bold">1</text>
        <text x="339" y="160" font-size="8.8" font-weight="bold">0..N</text>

        <line x1="570" y1="100" x2="570" y2="168" stroke="#111111" stroke-width="1.2"/>
        <text x="577" y="114" font-size="8.8" font-weight="bold">1</text>
        <text x="577" y="160" font-size="8.8" font-weight="bold">0..N</text>
    </svg>
    <div class="diagram-caption">Figure 3 : Modèle conceptuel des 8 tables SQLite avec cardinalités UML.</div>
</div>

<h2 class="page-break">3.3 Diagrammes de Séquence UML</h2>

<div class="diagram-box">
    <svg viewBox="0 0 660 220" xmlns="http://www.w3.org/2000/svg">
        <g stroke="#15803d" stroke-width="1.5" fill="none">
            <circle cx="55" cy="14" r="6"/>
            <line x1="55" y1="20" x2="55" y2="34"/>
            <line x1="45" y1="25" x2="65" y2="25"/>
            <line x1="55" y1="34" x2="48" y2="44"/>
            <line x1="55" y1="34" x2="62" y2="44"/>
        </g>
        <text x="55" y="55" text-anchor="middle" font-weight="bold" font-size="9.2" fill="#15803d">Étudiant</text>
        <line x1="55" y1="60" x2="55" y2="210" stroke="#15803d" stroke-dasharray="4,3"/>

        <rect x="170" y="18" width="115" height="28" fill="#f0f0f0" stroke="#111111"/>
        <text x="227" y="36" text-anchor="middle" font-weight="bold" font-size="9.5">Interface (JS)</text>
        <line x1="227" y1="46" x2="227" y2="210" stroke="#111111" stroke-dasharray="4,3"/>

        <rect x="350" y="18" width="120" height="28" fill="#f0f0f0" stroke="#111111"/>
        <text x="410" y="36" text-anchor="middle" font-weight="bold" font-size="9.5">routes_courses</text>
        <line x1="410" y1="46" x2="410" y2="210" stroke="#111111" stroke-dasharray="4,3"/>

        <rect x="520" y="18" width="125" height="28" fill="#f0f0f0" stroke="#111111"/>
        <text x="582" y="36" text-anchor="middle" font-weight="bold" font-size="9.5">SQLite &amp; ai_tutor</text>
        <line x1="582" y1="46" x2="582" y2="210" stroke="#111111" stroke-dasharray="4,3"/>

        <line x1="55" y1="80" x2="227" y2="80" stroke="#111111"/>
        <polygon points="227,80 219,76 219,84" fill="#111111"/>
        <text x="141" y="74" text-anchor="middle" font-size="8.4">1. Choisit réponse (A/B/C)</text>

        <line x1="227" y1="108" x2="410" y2="108" stroke="#111111"/>
        <polygon points="410,108 402,104 402,112" fill="#111111"/>
        <text x="318" y="102" text-anchor="middle" font-size="8.4">2. POST /api/lessons/id/quiz</text>

        <line x1="410" y1="136" x2="582" y2="136" stroke="#111111"/>
        <polygon points="582,136 574,132 574,140" fill="#111111"/>
        <text x="496" y="130" text-anchor="middle" font-size="8.2">3. Recalcul progression + feedback</text>

        <line x1="582" y1="165" x2="410" y2="165" stroke="#111111" stroke-dasharray="3,2"/>
        <polygon points="410,165 418,161 418,169" fill="#111111"/>
        <text x="496" y="159" text-anchor="middle" font-size="8.2">4. score, progression %, texte</text>

        <line x1="410" y1="194" x2="55" y2="194" stroke="#15803d" stroke-dasharray="3,2"/>
        <polygon points="55,194 63,190 63,198" fill="#15803d"/>
        <text x="232" y="188" text-anchor="middle" font-size="8.4" fill="#15803d">5. Affiche badge REUSSI, % mis à jour et explication</text>
    </svg>
    <div class="diagram-caption">Figure 4 : Diagramme de séquence A — Validation d'un quiz, recalcul de progression et retour pédagogique.</div>
</div>

<div class="diagram-box">
    <svg viewBox="0 0 660 245" xmlns="http://www.w3.org/2000/svg">
        <g stroke="#15803d" stroke-width="1.5" fill="none">
            <circle cx="48" cy="14" r="6"/>
            <line x1="48" y1="20" x2="48" y2="34"/>
            <line x1="38" y1="25" x2="58" y2="25"/>
            <line x1="48" y1="34" x2="41" y2="44"/>
            <line x1="48" y1="34" x2="55" y2="44"/>
        </g>
        <text x="48" y="55" text-anchor="middle" font-weight="bold" font-size="9" fill="#15803d">Étudiant</text>
        <line x1="48" y1="60" x2="48" y2="235" stroke="#15803d" stroke-dasharray="4,3"/>

        <rect x="155" y="18" width="135" height="28" fill="#f0f0f0" stroke="#111111"/>
        <text x="222" y="36" text-anchor="middle" font-weight="bold" font-size="9.2">routes_interactions</text>
        <line x1="222" y1="46" x2="222" y2="235" stroke="#111111" stroke-dasharray="4,3"/>

        <rect x="355" y="18" width="130" height="28" fill="#f0f0f0" stroke="#111111"/>
        <text x="420" y="36" text-anchor="middle" font-weight="bold" font-size="9.2">ai_tutor &amp; SQLite</text>
        <line x1="420" y1="46" x2="420" y2="235" stroke="#111111" stroke-dasharray="4,3"/>

        <g stroke="#1d4ed8" stroke-width="1.5" fill="none">
            <circle cx="595" cy="14" r="6"/>
            <line x1="595" y1="20" x2="595" y2="34"/>
            <line x1="585" y1="25" x2="605" y2="25"/>
            <line x1="595" y1="34" x2="588" y2="44"/>
            <line x1="595" y1="34" x2="602" y2="44"/>
        </g>
        <text x="595" y="55" text-anchor="middle" font-weight="bold" font-size="9" fill="#1d4ed8">Enseignant</text>
        <line x1="595" y1="60" x2="595" y2="235" stroke="#1d4ed8" stroke-dasharray="4,3"/>

        <line x1="48" y1="80" x2="222" y2="80" stroke="#15803d"/>
        <polygon points="222,80 214,76 214,84" fill="#15803d"/>
        <text x="135" y="74" text-anchor="middle" font-size="8.2">1. POST /assignments/id/tips (draft)</text>

        <line x1="222" y1="104" x2="420" y2="104" stroke="#111111"/>
        <polygon points="420,104 412,100 412,108" fill="#111111"/>
        <text x="321" y="98" text-anchor="middle" font-size="8.2">2. generate_assignment_tips()</text>

        <line x1="420" y1="126" x2="48" y2="126" stroke="#15803d" stroke-dasharray="3,2"/>
        <polygon points="48,126 56,122 56,130" fill="#15803d"/>
        <text x="234" y="120" text-anchor="middle" font-size="8.2" fill="#15803d">3. Retourne 3 conseils méthodologiques</text>

        <line x1="48" y1="154" x2="222" y2="154" stroke="#111111"/>
        <polygon points="222,154 214,150 214,158" fill="#111111"/>
        <text x="135" y="148" text-anchor="middle" font-size="8.2">4. POST /assignments/id/submit</text>

        <line x1="222" y1="176" x2="420" y2="176" stroke="#111111"/>
        <polygon points="420,176 412,172 412,180" fill="#111111"/>
        <text x="321" y="170" text-anchor="middle" font-size="8.2">5. INSERT/UPDATE submissions</text>

        <line x1="595" y1="202" x2="222" y2="202" stroke="#1d4ed8"/>
        <polygon points="222,202 230,198 230,206" fill="#1d4ed8"/>
        <text x="408" y="196" text-anchor="middle" font-size="8.2" fill="#1d4ed8">6. POST /submissions/id/grade (note 0..20 + commentaire)</text>

        <line x1="222" y1="224" x2="420" y2="224" stroke="#1d4ed8"/>
        <polygon points="420,224 412,220 412,228" fill="#1d4ed8"/>
        <text x="321" y="218" text-anchor="middle" font-size="8.2" fill="#1d4ed8">7. UPDATE note &amp; commentaire</text>
    </svg>
    <div class="diagram-caption">Figure 5 : Diagramme de séquence B — Demande de conseils, dépôt de devoir et correction sur 20.</div>
</div>

<h2>3.4 Diagramme d'Activité UML (Cycle de Vie d'un Devoir)</h2>
<div class="diagram-box">
    <svg viewBox="0 0 660 330" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="213" height="310" fill="#eff6ff" fill-opacity="0.35" stroke="#111111"/>
        <rect x="223" y="10" width="214" height="310" fill="#f8f8f8" stroke="#111111"/>
        <rect x="437" y="10" width="213" height="310" fill="#f0fdf4" fill-opacity="0.35" stroke="#111111"/>

        <rect x="10" y="10" width="213" height="24" fill="#dbeafe" stroke="#111111"/>
        <text x="116" y="26" text-anchor="middle" font-weight="bold" font-size="10" fill="#1d4ed8">ENSEIGNANT</text>
        <rect x="223" y="10" width="214" height="24" fill="#e5e5e5" stroke="#111111"/>
        <text x="330" y="26" text-anchor="middle" font-weight="bold" font-size="10">SYSTÈME EDUSIMPLE</text>
        <rect x="437" y="10" width="213" height="24" fill="#dcfce7" stroke="#111111"/>
        <text x="543" y="26" text-anchor="middle" font-weight="bold" font-size="10" fill="#15803d">ÉTUDIANT</text>

        <circle cx="42" cy="58" r="7" fill="#111111"/>
        <line x1="49" y1="58" x2="66" y2="58" stroke="#111111" stroke-width="1.3"/>
        <polygon points="66,58 60,55 60,61" fill="#111111"/>

        <rect x="66" y="42" width="142" height="32" rx="8" fill="#ffffff" stroke="#1d4ed8" stroke-width="1.4"/>
        <text x="137" y="56" text-anchor="middle" font-size="8.6">Créer devoir &amp; consigne</text>
        <text x="137" y="68" text-anchor="middle" font-size="8" fill="#444444">(POST /api/assignments)</text>

        <line x1="208" y1="58" x2="245" y2="58" stroke="#111111" stroke-width="1.3"/>
        <polygon points="245,58 239,55 239,61" fill="#111111"/>

        <rect x="245" y="42" width="170" height="32" rx="8" fill="#ffffff" stroke="#111111" stroke-width="1.3"/>
        <text x="330" y="56" text-anchor="middle" font-size="8.6">Publier devoir en SQLite</text>
        <text x="330" y="68" text-anchor="middle" font-size="8" fill="#444444">(Table assignments)</text>

        <line x1="415" y1="58" x2="458" y2="58" stroke="#111111" stroke-width="1.3"/>
        <polygon points="458,58 452,55 452,61" fill="#111111"/>

        <rect x="458" y="42" width="172" height="32" rx="8" fill="#ffffff" stroke="#15803d" stroke-width="1.4"/>
        <text x="544" y="56" text-anchor="middle" font-size="8.6">Consulter consigne &amp; délai</text>
        <text x="544" y="68" text-anchor="middle" font-size="8" fill="#444444">Rédiger brouillon / lien</text>

        <line x1="544" y1="74" x2="544" y2="94" stroke="#111111" stroke-width="1.3"/>
        <polygon points="544,94 541,88 547,88" fill="#111111"/>

        <polygon points="544,94 584,114 544,134 504,114" fill="#fefce8" stroke="#a16207" stroke-width="1.4"/>
        <text x="544" y="117" text-anchor="middle" font-size="8" font-weight="bold">Conseils IA ?</text>

        <line x1="504" y1="114" x2="412" y2="114" stroke="#a16207" stroke-width="1.2"/>
        <polygon points="412,114 418,111 418,117" fill="#a16207"/>
        <text x="470" y="108" text-anchor="middle" font-size="7.8" fill="#a16207">[Oui]</text>

        <rect x="248" y="98" width="164" height="32" rx="8" fill="#ffffff" stroke="#a16207" stroke-width="1.3"/>
        <text x="330" y="112" text-anchor="middle" font-size="8.4">Générer 3 conseils ciblés</text>
        <text x="330" y="124" text-anchor="middle" font-size="7.8" fill="#444444">(ai_tutor.py + fallback)</text>

        <line x1="330" y1="130" x2="330" y2="156" stroke="#a16207" stroke-width="1.2"/>
        <line x1="330" y1="156" x2="458" y2="156" stroke="#a16207" stroke-width="1.2"/>
        <polygon points="458,156 452,153 452,159" fill="#a16207"/>

        <line x1="544" y1="134" x2="544" y2="144" stroke="#111111" stroke-width="1.2"/>
        <polygon points="544,144 541,138 547,138" fill="#111111"/>
        <text x="562" y="142" font-size="7.8" fill="#15803d">[Non]</text>

        <rect x="458" y="144" width="172" height="32" rx="8" fill="#ffffff" stroke="#15803d" stroke-width="1.4"/>
        <text x="544" y="158" text-anchor="middle" font-size="8.6">Déposer ou modifier rendu</text>
        <text x="544" y="170" text-anchor="middle" font-size="8" fill="#444444">(POST /assignments/id/submit)</text>

        <line x1="544" y1="176" x2="544" y2="198" stroke="#111111" stroke-width="1.2"/>
        <line x1="544" y1="198" x2="415" y2="198" stroke="#111111" stroke-width="1.2"/>
        <polygon points="415,198 421,195 421,201" fill="#111111"/>

        <rect x="245" y="182" width="170" height="32" rx="8" fill="#ffffff" stroke="#111111" stroke-width="1.3"/>
        <text x="330" y="196" text-anchor="middle" font-size="8.6">Sauvegarder soumission</text>
        <text x="330" y="208" text-anchor="middle" font-size="8" fill="#444444">(UNIQUE assignment, student)</text>

        <line x1="245" y1="198" x2="198" y2="198" stroke="#111111" stroke-width="1.2"/>
        <polygon points="198,198 204,195 204,201" fill="#111111"/>

        <rect x="34" y="182" width="164" height="32" rx="8" fill="#ffffff" stroke="#1d4ed8" stroke-width="1.4"/>
        <text x="116" y="196" text-anchor="middle" font-size="8.6">Évaluer rendu &amp; saisir note</text>
        <text x="116" y="208" text-anchor="middle" font-size="8" fill="#444444">(Note 0..20 + commentaire)</text>

        <line x1="116" y1="214" x2="116" y2="256" stroke="#111111" stroke-width="1.2"/>
        <line x1="116" y1="256" x2="245" y2="256" stroke="#111111" stroke-width="1.2"/>
        <polygon points="245,256 239,253 239,259" fill="#111111"/>

        <rect x="245" y="240" width="170" height="32" rx="8" fill="#ffffff" stroke="#111111" stroke-width="1.3"/>
        <text x="330" y="254" text-anchor="middle" font-size="8.5">Valider borne [0..20] &amp; MAJ</text>
        <text x="330" y="266" text-anchor="middle" font-size="8" fill="#444444">(POST /submissions/id/grade)</text>

        <line x1="415" y1="256" x2="458" y2="256" stroke="#111111" stroke-width="1.2"/>
        <polygon points="458,256 452,253 452,259" fill="#111111"/>

        <rect x="458" y="240" width="142" height="32" rx="8" fill="#ffffff" stroke="#15803d" stroke-width="1.4"/>
        <text x="529" y="254" text-anchor="middle" font-size="8.6">Consulter note /20</text>
        <text x="529" y="266" text-anchor="middle" font-size="8" fill="#444444">&amp; remarque prof</text>

        <line x1="600" y1="256" x2="622" y2="256" stroke="#111111" stroke-width="1.2"/>
        <polygon points="622,256 616,253 616,259" fill="#111111"/>
        <circle cx="631" cy="256" r="9" fill="#ffffff" stroke="#111111" stroke-width="1.5"/>
        <circle cx="631" cy="256" r="5.5" fill="#111111"/>
    </svg>
    <div class="diagram-caption">Figure 6 : Diagramme d'activité UML à 3 couloirs décrivant le cycle de vie complet d'un devoir dans EduSimple.</div>
</div>

<h1 class="page-break">Chapitre 4 : Modèle Relationnel de Données (MLD &amp; 3NF)</h1>

<h2>4.1 Justification de la 3ème Forme Normale (3NF)</h2>
<ul>
    <li><strong>Première Forme Normale (1NF) :</strong> Chaque attribut des 8 tables possède une valeur atomique (aucun tableau ni liste stockée dans une colonne). Chaque table dispose d'une clé primaire entière auto-incrémentée (<code>id</code>).</li>
    <li><strong>Deuxième Forme Normale (2NF) :</strong> Tous les attributs non-clés dépendent pleinement de la clé primaire (et des couples uniques composites <code>(student_id, course_id)</code> et <code>(assignment_id, student_id)</code>), sans dépendance partielle.</li>
    <li><strong>Troisième Forme Normale (3NF) :</strong> Aucune dépendance transitive n'existe : le nom de l'enseignant n'est jamais dupliqué dans <code>courses</code> (il est référencé via <code>#teacher_id</code>), le code ou titre du cours n'est pas copié dans <code>enrollments</code> ou <code>assignments</code>, et les notes restent isolées dans <code>submissions</code>.</li>
</ul>

<h2>4.2 Schéma Relationnel Textuel Complet (MLD)</h2>
<div class="mld-box">
<strong>users</strong> (<u>id</u>, nom, email*, password_hash, role)<br>
<strong>courses</strong> (<u>id</u>, code*, titre, description, #teacher_id)<br>
<strong>lessons</strong> (<u>id</u>, #course_id, titre, contenu, quiz_question, quiz_opt_a, quiz_opt_b, quiz_opt_c, quiz_correct)<br>
<strong>enrollments</strong> (<u>id</u>, #student_id, #course_id, progression) &nbsp;&nbsp;[UNIQUE(#student_id, #course_id)]<br>
<strong>quiz_results</strong> (<u>id</u>, #student_id, #lesson_id, score, reussi, date_passage)<br>
<strong>assignments</strong> (<u>id</u>, #course_id, titre, description, date_limite)<br>
<strong>submissions</strong> (<u>id</u>, #assignment_id, #student_id, contenu, note, commentaire, date_depot) &nbsp;&nbsp;[UNIQUE(#assignment_id, #student_id)]<br>
<strong>messages</strong> (<u>id</u>, #course_id, #author_id, question, reponse_prof, date_creation)
</div>

<h2>4.3 Dictionnaire des Tables, Contraintes SQL et Règles de Conception</h2>
<table>
    <thead>
        <tr>
            <th style="width:16%;">Table</th>
            <th style="width:28%;">Clés &amp; Contraintes SQL (<code>database.py</code>)</th>
            <th>Rôle Métier &amp; Choix d'Ingénierie</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><code>users</code></td>
            <td>PK <code>id</code>, <code>email UNIQUE</code>, <code>CHECK(role IN ('etudiant','enseignant','admin'))</code></td>
            <td>Stocke les comptes utilisateurs avec mot de passe haché en SHA-256 et rôle verrouillé par contrainte SQL.</td>
        </tr>
        <tr>
            <td><code>courses</code></td>
            <td>PK <code>id</code>, <code>code UNIQUE</code>, FK <code>teacher_id -&gt; users(id)</code></td>
            <td>Catalogue des modules pédagogiques rattachés à leur enseignant responsable.</td>
        </tr>
        <tr>
            <td><code>lessons</code></td>
            <td>PK <code>id</code>, FK <code>course_id -&gt; courses(id) ON DELETE CASCADE</code></td>
            <td>Chapitres avec QCM intégré. <strong>Règle sécurité :</strong> <code>quiz_correct</code> est retiré côté serveur avant envoi à l'étudiant.</td>
        </tr>
        <tr>
            <td><code>enrollments</code></td>
            <td>PK <code>id</code>, FK <code>student_id</code>, FK <code>course_id (CASCADE)</code>, <code>UNIQUE(student_id, course_id)</code></td>
            <td>Table d'association N..M empêchant les doublons d'inscription et mémorisant <code>progression</code> (0 à 100%).</td>
        </tr>
        <tr>
            <td><code>quiz_results</code></td>
            <td>PK <code>id</code>, FK <code>student_id</code>, FK <code>lesson_id (CASCADE)</code></td>
            <td>Historique horodaté des passages de quiz permettant de calculer le nombre de leçons distinctes validées.</td>
        </tr>
        <tr>
            <td><code>assignments</code></td>
            <td>PK <code>id</code>, FK <code>course_id -&gt; courses(id) ON DELETE CASCADE</code></td>
            <td>Travaux pratiques publiés par l'enseignant avec consigne et date limite.</td>
        </tr>
        <tr>
            <td><code>submissions</code></td>
            <td>PK <code>id</code>, FK <code>assignment_id (CASCADE)</code>, FK <code>student_id</code>, <code>UNIQUE(assignment_id, student_id)</code></td>
            <td>Garantit un seul dépôt éditable par étudiant et par devoir, tout en conservant la note (<code>0..20</code>) et le commentaire.</td>
        </tr>
        <tr>
            <td><code>messages</code></td>
            <td>PK <code>id</code>, FK <code>course_id (CASCADE)</code>, FK <code>author_id -&gt; users(id)</code></td>
            <td>Questions des étudiants rattachées à un cours et réponse officielle facultative de l'enseignant (<code>reponse_prof</code>).</td>
        </tr>
    </tbody>
</table>

<h1 class="page-break">Chapitre 5 : Réalisation, Interfaces, Sécurité et Difficultés</h1>

<h2>5.1 Structure Modulaire du Code Source</h2>
<table>
    <thead><tr><th style="width:26%;">Fichier / Dossier</th><th>Responsabilité Applicative</th></tr></thead>
    <tbody>
        <tr><td><code>config.py</code></td><td>Lecture des variables d'environnement depuis <code>.env</code> (sans dépendance externe) et définition des directives pédagogiques du tuteur.</td></tr>
        <tr><td><code>database.py</code></td><td>Initialisation des 8 tables SQLite, activation de <code>PRAGMA foreign_keys = ON</code> et jeu de données initial (5 utilisateurs, 3 cours).</td></tr>
        <tr><td><code>auth.py</code></td><td>Gestion des jetons Bearer en session (<code>secrets.token_hex</code>) et contrôleur RBAC <code>require_roles(allowed_roles)</code>.</td></tr>
        <tr><td><code>ai_tutor.py</code></td><td>Génération JSON structurée de cours/leçons/quiz, retours sur quiz, conseils méthodologiques sur devoirs et tuteur avec repli hors-ligne.</td></tr>
        <tr><td><code>routes_courses.py</code></td><td>Endpoints REST <code>/api/courses</code>, génération auto, inscriptions, leçons, soumission de quiz et suivi de progression.</td></tr>
        <tr><td><code>routes_interactions.py</code></td><td>Endpoints REST pour les devoirs, conseils, notations <code>/20</code>, forum, gestion des étudiants, statistiques admin et chat tuteur.</td></tr>
        <tr><td><code>app.py</code></td><td>Assemblage des routeurs FastAPI, authentification <code>/api/login</code>, <code>/api/logout</code>, <code>/api/me</code> et montage des fichiers statiques.</td></tr>
        <tr><td><code>static/</code></td><td>Frontend Google Flexbox avec Material Symbols (<code>index.html</code>, <code>style.css</code>, <code>script.js</code>) sans aucune dépendance Node.</td></tr>
    </tbody>
</table>

<h2>5.2 Présentation des Interfaces Réalisées</h2>
<p>
    Toutes les captures ci-dessous ont été réalisées en conditions réelles d'exécution sur le serveur local <strong>EduSimple</strong>
    (<code>http://127.0.0.1:8001</code>). Elles mettent en évidence l'identité visuelle dédiée à chaque rôle :
    <span class="pill-green">Vert : Étudiant</span>, <span class="pill-blue">Bleu : Enseignant</span> et <span class="pill-red">Rouge : Admin</span>.
</p>

<div class="shot-card">
    <img src="screenshots/login.png" alt="Page de connexion EduSimple"/>
    <div class="diagram-caption">Capture 1 : Écran d'authentification avec formulaire email/mot de passe et accès rapide aux 3 rôles.</div>
</div>

<div class="shot-card">
    <img src="screenshots/student.png" alt="Catalogue Etudiant"/>
    <div class="diagram-caption">Capture 2 : Espace Étudiant (Thème Vert) — Catalogue des cours, statut d'inscription et barre de progression.</div>
</div>

<div class="shot-card page-break">
    <img src="screenshots/student_lesson_quiz.png" alt="Lecon et Quiz Etudiant"/>
    <div class="diagram-caption">Capture 3 : Espace Étudiant — Lecture de leçon, validation du quiz QCM, mise à jour de la progression (50%) et retour pédagogique.</div>
</div>

<div class="shot-card">
    <img src="screenshots/student_progress.png" alt="Suivi progression etudiant"/>
    <div class="diagram-caption">Capture 4 : Espace Étudiant — Tableau de suivi personnel des apprentissages (quiz réussis et progression par module).</div>
</div>

<div class="shot-card page-break">
    <img src="screenshots/student_assignments_tips.png" alt="Devoirs et conseils etudiant"/>
    <div class="diagram-caption">Capture 5 : Espace Étudiant — Dépôt de devoir et obtention de conseils méthodologiques personnalisés sur le brouillon saisi.</div>
</div>

<div class="shot-card">
    <img src="screenshots/student_forum.png" alt="Forum etudiant"/>
    <div class="diagram-caption">Capture 6 : Espace Étudiant — Forum d'interactions permettant de poser une question rattachée à un module précis.</div>
</div>

<div class="shot-card page-break">
    <img src="screenshots/student_tutor.png" alt="Tuteur pedagogique etudiant"/>
    <div class="diagram-caption">Capture 7 : Espace Étudiant — Tuteur pédagogique interactif contextualisé par cours avec suggestions rapides.</div>
</div>

<div class="shot-card">
    <img src="screenshots/teacher.png" alt="Gestion cours enseignant"/>
    <div class="diagram-caption">Capture 8 : Espace Enseignant (Thème Bleu) — Génération automatique d'un cours complet (2 chapitres + quiz) ou ajout manuel.</div>
</div>

<div class="shot-card page-break">
    <img src="screenshots/teacher_students.png" alt="Liste etudiants enseignant"/>
    <div class="diagram-caption">Capture 9 : Espace Enseignant — Ajout d'un nouvel étudiant, inscription directe à un cours et tableau des moyennes.</div>
</div>

<div class="shot-card">
    <img src="screenshots/teacher_grading.png" alt="Correction devoirs enseignant"/>
    <div class="diagram-caption">Capture 10 : Espace Enseignant — Publication de devoirs et grille de correction des soumissions étudiantes (note /20 + remarque).</div>
</div>

<div class="shot-card page-break">
    <img src="screenshots/teacher_progress.png" alt="Suivi classe enseignant"/>
    <div class="diagram-caption">Capture 11 : Espace Enseignant — Suivi global de l'avancement de l'ensemble de la classe par module.</div>
</div>

<div class="shot-card">
    <img src="screenshots/admin.png" alt="Tableau de bord admin"/>
    <div class="diagram-caption">Capture 12 : Espace Administrateur (Thème Rouge) — Tableau de bord des compteurs globaux et annuaire des utilisateurs.</div>
</div>

<h2 class="page-break">5.3 Mécanismes de Sécurité Implémentés</h2>
<p>La sécurité d'EduSimple s'appuie sur quatre verrous vérifiables côté serveur (extraits exacts du code source) :</p>
<ol>
    <li><strong>Contrôle d'accès RBAC strict (<code>auth.py</code>) :</strong> Chaque route sensible vérifie le rôle du porteur de jeton avant toute opération SQL.</li>
</ol>
<pre>def require_roles(allowed_roles):
    def checker(user=Depends(get_current_user)):
        if user["role"] not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail=f"Acces refuse. Role requis : {{', '.join(allowed_roles)}}",
            )
        return user
    return checker</pre>
<ol start="2">
    <li><strong>Confidentialité des corrigés de quiz (<code>routes_courses.py</code>) :</strong> Lorsqu'un étudiant charge les leçons d'un module, la colonne <code>quiz_correct</code> est supprimée du JSON avant l'envoi HTTP.</li>
</ol>
<pre>if user["role"] == "etudiant":
    qr = conn.execute(
        "SELECT score, reussi FROM quiz_results WHERE student_id = ? AND lesson_id = ? ORDER BY id DESC LIMIT 1",
        (user["id"], l["id"]),
    ).fetchone()
    item["quiz_reussi"] = bool(qr["reussi"]) if qr else False
    item["dernier_score"] = qr["score"] if qr else None
    item.pop("quiz_correct", None)</pre>
<ol start="3">
    <li><strong>Validation des bornes métier (<code>routes_interactions.py</code>) :</strong> Les notes attribuées par l'enseignant sont strictement bornées entre <code>0</code> et <code>20</code> (<code>if data.note &lt; 0 or data.note &gt; 20: raise HTTPException(status_code=400, ...)</code>).</li>
    <li><strong>Protection des clés secrètes (<code>config.py</code> &amp; <code>.gitignore</code>) :</strong> Les clés API sont chargées exclusivement côté backend depuis un fichier <code>.env</code> ignoré par Git (seul <code>.env.example</code> est versionné sur GitHub).</li>
</ol>

<h2>5.4 Difficultés Rencontrées et Solutions Apportées</h2>
<table>
    <thead>
        <tr><th style="width:28%;">Difficulté Rencontrée</th><th style="width:24%;">Impact</th><th>Solution Technique Implémentée</th></tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Cloisonnement RBAC sur l'inscription</strong></td>
            <td>Risque qu'un enseignant ou admin s'inscrive comme étudiant et fausse les statistiques.</td>
            <td>Verrouillage strict de <code>POST /api/courses/{{id}}/enroll</code> avec <code>require_roles(["etudiant"])</code> (HTTP 403 sinon) et adaptation de l'UI enseignant.</td>
        </tr>
        <tr>
            <td><strong>Robustesse des réponses JSON générées</strong></td>
            <td>Un modèle externe peut entourer sa sortie de balises Markdown ou être temporairement injoignable.</td>
            <td>Nettoyage par expression régulière dans <code>_extract_json()</code> et basculement transparent vers un générateur de secours déterministe local.</td>
        </tr>
        <tr>
            <td><strong>Intégrité référentielle SQLite</strong></td>
            <td>Par défaut, SQLite n'applique pas les suppressions en cascade (<code>ON DELETE CASCADE</code>).</td>
            <td>Exécution systématique de <code>PRAGMA foreign_keys = ON</code> dans <code>get_db()</code> à chaque ouverture de connexion.</td>
        </tr>
        <tr>
            <td><strong>Sécurité lors du push GitHub</strong></td>
            <td>Exposition potentielle de la clé API présente dans le fichier <code>.env</code> local.</td>
            <td>Création d'un <code>.gitignore</code> excluant <code>.env</code>, <code>__pycache__/</code> et <code>.pytest_cache/</code> + fourniture de <code>.env.example</code>.</td>
        </tr>
    </tbody>
</table>

<h1 class="page-break">Chapitre 6 : Tests, Validation et Scénario de Démonstration</h1>

<h2>6.1 Tests Automatisés (Pytest + FastAPI TestClient)</h2>
<p>
    La suite <code>test_app.py</code> exécute 6 tests de bout en bout vérifiant la connexion multi-rôles, l'isolation RBAC (codes <code>403</code>),
    la génération complète de cours et de leçons, le passage d'un quiz avec retour pédagogique, l'aide aux devoirs, le chat tuteur
    et les statistiques administrateur.
</p>
<div class="shot-card">
    <img src="screenshots/pytest_results.png" alt="Resultats Pytest 6 passed"/>
    <div class="diagram-caption">Capture 13 : Sortie réelle du terminal lors de l'exécution de <code>python -m pytest test_app.py -v</code> (6/6 tests réussis en 15.69s).</div>
</div>

<h2>6.2 Matrice des Tests Fonctionnels Manuels</h2>
<table>
    <thead>
        <tr><th style="width:7%;">ID</th><th style="width:30%;">Scénario Testé</th><th style="width:14%;">Rôle</th><th style="width:27%;">Résultat Attendu</th><th style="width:10%;">Statut</th><th style="width:12%;">Preuve</th></tr>
    </thead>
    <tbody>
        <tr><td><code>T01</code></td><td>Connexion rapide Étudiant / Prof / Admin</td><td>Tous</td><td>Redirection vers l'interface dédiée et couleur associée</td><td><span class="pill-green">Validé</span></td><td>Capture 1</td></tr>
        <tr><td><code>T02</code></td><td>Inscription au catalogue de cours</td><td>Étudiant</td><td>Badge <code>INSCRIT</code> et barre de progression à 0%</td><td><span class="pill-green">Validé</span></td><td>Capture 2</td></tr>
        <tr><td><code>T03</code></td><td>Soumission d'un quiz QCM</td><td>Étudiant</td><td>Progression recalculée (50%) + retour pédagogique</td><td><span class="pill-green">Validé</span></td><td>Capture 3</td></tr>
        <tr><td><code>T04</code></td><td>Consultation du tableau Ma Progression</td><td>Étudiant</td><td>Affichage des quiz validés et pourcentages exacts</td><td><span class="pill-green">Validé</span></td><td>Capture 4</td></tr>
        <tr><td><code>T05</code></td><td>Demande de conseils sur un devoir</td><td>Étudiant</td><td>3 conseils méthodologiques adaptés au brouillon</td><td><span class="pill-green">Validé</span></td><td>Capture 5</td></tr>
        <tr><td><code>T06</code></td><td>Publication d'une question sur le forum</td><td>Étudiant</td><td>Question associée au module et visible par le prof</td><td><span class="pill-green">Validé</span></td><td>Capture 6</td></tr>
        <tr><td><code>T07</code></td><td>Interaction avec le Tuteur Pédagogique</td><td>Étudiant</td><td>Réponse claire contextualisée dans la fenêtre chat</td><td><span class="pill-green">Validé</span></td><td>Capture 7</td></tr>
        <tr><td><code>T08</code></td><td>Génération automatique d'un cours complet</td><td>Enseignant</td><td>Création cours + 2 leçons + 2 QCM en 1 clic</td><td><span class="pill-green">Validé</span></td><td>Capture 8</td></tr>
        <tr><td><code>T09</code></td><td>Ajout et inscription directe d'un étudiant</td><td>Enseignant</td><td>Étudiant créé et inscrit dans le module choisi</td><td><span class="pill-green">Validé</span></td><td>Capture 9</td></tr>
        <tr><td><code>T10</code></td><td>Correction et notation d'un devoir (/20)</td><td>Enseignant</td><td>Note et commentaire enregistrés et visibles côté élève</td><td><span class="pill-green">Validé</span></td><td>Capture 10</td></tr>
        <tr><td><code>T11</code></td><td>Consultation du suivi global de classe</td><td>Enseignant</td><td>Tableau consolidé des avancements étudiants</td><td><span class="pill-green">Validé</span></td><td>Capture 11</td></tr>
        <tr><td><code>T12</code></td><td>Supervision des statistiques et annuaire</td><td>Admin</td><td>Compteurs globaux exacts et liste utilisateurs</td><td><span class="pill-green">Validé</span></td><td>Capture 12</td></tr>
    </tbody>
</table>

<h2 class="page-break">6.3 Matrice des Tests de Sécurité (RBAC &amp; Intégrité)</h2>
<table>
    <thead>
        <tr><th style="width:7%;">ID</th><th style="width:36%;">Vecteur / Endpoint Testé</th><th style="width:20%;">Contrôle Appliqué</th><th style="width:25%;">Réponse Observée</th><th style="width:12%;">Statut</th></tr>
    </thead>
    <tbody>
        <tr><td><code>S01</code></td><td>Un enseignant appelle <code>POST /api/courses/1/enroll</code></td><td><code>require_roles(["etudiant"])</code></td><td>HTTP <code>403 Forbidden</code> (<code>test_02</code>)</td><td><span class="pill-green">Validé</span></td></tr>
        <tr><td><code>S02</code></td><td>Un étudiant appelle <code>POST /api/courses</code> ou <code>/generate</code></td><td><code>require_roles(["enseignant","admin"])</code></td><td>HTTP <code>403 Forbidden</code> (<code>test_03</code>)</td><td><span class="pill-green">Validé</span></td></tr>
        <tr><td><code>S03</code></td><td>Un étudiant lit <code>GET /api/courses/1/lessons</code></td><td><code>item.pop("quiz_correct", None)</code></td><td>Champ <code>quiz_correct</code> absent du JSON</td><td><span class="pill-green">Validé</span></td></tr>
        <tr><td><code>S04</code></td><td>Requête API protégée sans jeton ou jeton expiré</td><td><code>get_current_user</code></td><td>HTTP <code>401 Unauthorized</code></td><td><span class="pill-green">Validé</span></td></tr>
        <tr><td><code>S05</code></td><td>Notation invalide (&lt; 0 ou &gt; 20) sur <code>/grade</code></td><td>Validation <code>0 &lt;= note &lt;= 20</code></td><td>HTTP <code>400 Bad Request</code></td><td><span class="pill-green">Validé</span></td></tr>
    </tbody>
</table>

<h2>6.4 Scénario de Démonstration pour la Soutenance</h2>
<div class="callout">
    <ol style="margin-bottom:0;">
        <li><strong>Étape 1 — Connexion Étudiant (Thème Vert) :</strong> Ouvrir <code>http://127.0.0.1:8001</code>, cliquer sur <em>Étudiant</em>, ouvrir le cours <em>GL-M2-01</em>, valider le quiz du Chapitre 1 et constater la montée de progression à 50% + le retour pédagogique.</li>
        <li><strong>Étape 2 — Devoirs, Conseils &amp; Tuteur :</strong> Passer dans <em>Mes Devoirs</em>, demander des conseils sur un brouillon, puis poser une question technique au <em>Tuteur</em> contextualisé.</li>
        <li><strong>Étape 3 — Bascule Enseignant (Thème Bleu) :</strong> Se déconnecter, cliquer sur <em>Enseignant</em>, générer automatiquement un cours sur un sujet libre, puis ouvrir <em>Devoirs &amp; Notes</em> pour noter une soumission sur 20.</li>
        <li><strong>Étape 4 — Bascule Administrateur (Thème Rouge) :</strong> Se connecter en <em>Admin</em> pour vérifier la mise à jour instantanée des compteurs globaux.</li>
        <li><strong>Étape 5 — Vérification Finale :</strong> Lancer <code>python -m pytest test_app.py -v</code> en terminal pour démontrer les 6 tests automatisés au vert.</li>
    </ol>
</div>

<h1 class="page-break">Conclusion Générale, Limites et Perspectives</h1>

<h2>Bilan des Objectifs Accomplis</h2>
<p>
    La plateforme <strong>EduSimple</strong> répond de manière rigoureuse et complète aux six objectifs du module PFEL.
    L'analyse préalable a permis d'éliminer toute complexité superflue tout en conservant un socle complet : gestion modulaire des cours,
    interactions actives via devoirs/forum/tuteur, suivi temps-réel des quiz, séparation visuelle immédiate des rôles, base relationnelle
    normalisée 3NF et validation automatisée par Pytest. L'architecture modulaire choisie rend le code source parfaitement lisible et
    facilement maintenable.
</p>

<h2>Limites Actuelles et Perspectives d'Évolution</h2>
<table>
    <thead>
        <tr><th style="width:28%;">Composant</th><th style="width:34%;">Limite Actuelle (Version TP)</th><th style="width:38%;">Perspective d'Évolution Future</th></tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Base de données</strong></td>
            <td>SQLite local mono-fichier (adapté à un poste ou un prototype universitaire).</td>
            <td>Migration transparente vers PostgreSQL pour un déploiement multi-utilisateurs massif.</td>
        </tr>
        <tr>
            <td><strong>Sessions &amp; Hachage</strong></td>
            <td>Dictionnaire <code>SESSIONS</code> en mémoire et hachage SHA-256 simple.</td>
            <td>Utilisation de jetons JWT signés stateless et hachage <code>bcrypt</code> ou <code>Argon2</code> avec sel unique.</td>
        </tr>
        <tr>
            <td><strong>Rendus &amp; Supports</strong></td>
            <td>Soumissions sous forme de texte ou lien GitHub ; leçons textuelles.</td>
            <td>Téléversement de fichiers PDF et indexation vectorielle (RAG) sur les supports du professeur.</td>
        </tr>
        <tr>
            <td><strong>Export Académique</strong></td>
            <td>Consultation des moyennes directement dans le tableau de bord web.</td>
            <td>Export des relevés de notes en CSV/PDF et génération d'attestations de réussite signées.</td>
        </tr>
    </tbody>
</table>

<div class="qr-card" style="background:#f7f7f7; margin-top:14px;">
    <img src="github_qr.svg" alt="QR Code GitHub"/>
    <div>
        <div style="font-weight:bold; font-size:10.2pt; margin-bottom:3px;">Code Source &amp; Dépôt GitHub Officiel</div>
        <div style="font-size:9.2pt; margin-bottom:3px;">Dépôt : <a href="{GITHUB_URL}" style="color:#111111; font-weight:bold;">{GITHUB_URL}</a></div>
        <div style="font-size:8.6pt; color:#333333;">Scannez ce QR Code pour accéder directement au code source complet, au guide de lancement (<code>lancer_projet.bat</code>) et aux tests Pytest.</div>
    </div>
</div>

<h1>Bibliographie et Webographie</h1>
<table>
    <thead><tr><th style="width:8%;">Réf.</th><th>Source et Référence Documentaire</th></tr></thead>
    <tbody>
        <tr><td><code>[1]</code></td><td>Tiangolo S., <em>FastAPI Framework Official Documentation — Security, Dependencies &amp; APIRouter</em>, <code>https://fastapi.tiangolo.com/</code>.</td></tr>
        <tr><td><code>[2]</code></td><td>SQLite Consortium, <em>SQLite Foreign Key Support &amp; Relational Constraints Documentation</em>, <code>https://www.sqlite.org/foreignkeys.html</code>.</td></tr>
        <tr><td><code>[3]</code></td><td>Pydantic Services Inc., <em>Pydantic v2 Data Validation &amp; BaseModel Specification</em>, <code>https://docs.pydantic.dev/</code>.</td></tr>
        <tr><td><code>[4]</code></td><td>Krekel H. et al., <em>Pytest Framework &amp; FastAPI TestClient Testing Guide</em>, <code>https://docs.pytest.org/</code>.</td></tr>
        <tr><td><code>[5]</code></td><td>MDN Web Docs (Mozilla), <em>CSS Flexible Box Layout (Flexbox) &amp; Fetch API</em>, <code>https://developer.mozilla.org/</code>.</td></tr>
        <tr><td><code>[6]</code></td><td>Google Fonts, <em>Roboto Typography &amp; Material Symbols Outlined Iconography</em>, <code>https://fonts.google.com/</code>.</td></tr>
        <tr><td><code>[7]</code></td><td>Object Management Group (OMG), <em>Unified Modeling Language (UML) Specification v2.5.1</em> (Cas d'utilisation, Classes, Séquence, Activité).</td></tr>
        <tr><td><code>[8]</code></td><td>Codd E. F., <em>Further Normalization of the Data Base Relational Model (1NF, 2NF, 3NF)</em>, Courant Computer Science Symposia.</td></tr>
    </tbody>
</table>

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
