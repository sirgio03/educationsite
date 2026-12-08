let TOKEN = localStorage.getItem("edusimple_token") || null;
let CURRENT_USER = null;
let CURRENT_TAB = "courses";
let SELECTED_COURSE = null;
let CHAT_HISTORY = [
    {
        sender: "bot",
        text: "Bonjour ! Je suis votre tuteur pedagogique. Posez-moi une question sur un cours ou demandez un conseil pour vos exercices."
    }
];

async function api(url, method = "GET", body = null) {
    const headers = { "Content-Type": "application/json" };
    if (TOKEN) {
        headers["Authorization"] = "Bearer " + TOKEN;
    }
    const opts = { method, headers };
    if (body) opts.body = JSON.stringify(body);

    const res = await fetch(url, opts);
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
        throw new Error(data.detail || "Erreur serveur");
    }
    return data;
}

function showFlash(text) {
    const el = document.getElementById("flash-msg");
    el.textContent = text;
    el.classList.remove("hidden");
    setTimeout(() => el.classList.add("hidden"), 4500);
}

async function handleLogin(event) {
    event.preventDefault();
    const email = document.getElementById("login-email").value;
    const password = document.getElementById("login-password").value;
    await doLogin(email, password);
}

async function quickLogin(email) {
    document.getElementById("login-email").value = email;
    document.getElementById("login-password").value = "123456";
    await doLogin(email, "123456");
}

async function doLogin(email, password) {
    const errEl = document.getElementById("login-error");
    errEl.classList.add("hidden");
    try {
        const res = await api("/api/login", "POST", { email, password });
        TOKEN = res.token;
        CURRENT_USER = res.user;
        localStorage.setItem("edusimple_token", TOKEN);
        startApp();
    } catch (e) {
        errEl.textContent = e.message;
        errEl.classList.remove("hidden");
    }
}

async function logout() {
    try {
        await api("/api/logout", "POST");
    } catch (e) {}
    TOKEN = null;
    CURRENT_USER = null;
    SELECTED_COURSE = null;
    localStorage.removeItem("edusimple_token");
    document.body.className = "";
    document.getElementById("app-view").classList.add("hidden");
    document.getElementById("navbar").classList.add("hidden");
    document.getElementById("user-info").classList.add("hidden");
    document.getElementById("login-view").classList.remove("hidden");
}

function startApp() {
    document.body.className = "role-" + CURRENT_USER.role;
    document.getElementById("login-view").classList.add("hidden");
    document.getElementById("app-view").classList.remove("hidden");
    document.getElementById("navbar").classList.remove("hidden");
    document.getElementById("user-info").classList.remove("hidden");

    document.getElementById("user-name").textContent = CURRENT_USER.nom;
    document.getElementById("user-role").textContent = CURRENT_USER.role.toUpperCase();

    CURRENT_TAB = CURRENT_USER.role === "admin" ? "admin" : "courses";
    renderNavbar();
    renderCurrentTab();
}

function renderNavbar() {
    const nav = document.getElementById("navbar");
    let tabs = [];

    if (CURRENT_USER.role === "etudiant") {
        tabs = [
            { id: "courses", label: "Cours", icon: "menu_book" },
            { id: "progress", label: "Ma Progression", icon: "trending_up" },
            { id: "assignments", label: "Mes Devoirs", icon: "assignment" },
            { id: "forum", label: "Forum", icon: "forum" },
            { id: "chat", label: "Tuteur", icon: "smart_toy" },
        ];
    } else if (CURRENT_USER.role === "enseignant") {
        tabs = [
            { id: "courses", label: "Gestion des Cours", icon: "menu_book" },
            { id: "students", label: "Etudiants", icon: "group" },
            { id: "assignments", label: "Devoirs & Notes", icon: "assignment_turned_in" },
            { id: "forum", label: "Forum", icon: "forum" },
            { id: "progress", label: "Suivi Classe", icon: "analytics" },
        ];
    } else {
        tabs = [
            { id: "admin", label: "Tableau de Bord", icon: "dashboard" },
            { id: "courses", label: "Cours", icon: "menu_book" },
            { id: "students", label: "Etudiants", icon: "group" },
        ];
    }

    nav.innerHTML = tabs
        .map(
            (t) =>
                `<button class="${CURRENT_TAB === t.id ? "active" : ""}" onclick="switchTab('${t.id}')">
                    <span class="material-symbols-outlined icon">${t.icon}</span>
                    <span>${t.label}</span>
                </button>`
        )
        .join("");
}

function switchTab(tabId) {
    CURRENT_TAB = tabId;
    SELECTED_COURSE = null;
    renderNavbar();
    renderCurrentTab();
}

async function renderCurrentTab() {
    if (CURRENT_TAB === "courses") await renderCoursesPage();
    else if (CURRENT_TAB === "lessons") await renderLessonsPage();
    else if (CURRENT_TAB === "progress") await renderProgressPage();
    else if (CURRENT_TAB === "assignments") await renderAssignmentsPage();
    else if (CURRENT_TAB === "forum") await renderForumPage();
    else if (CURRENT_TAB === "students") await renderStudentsPage();
    else if (CURRENT_TAB === "admin") await renderAdminPage();
    else if (CURRENT_TAB === "chat") await renderChatPage();
}

async function renderCoursesPage() {
    const content = document.getElementById("page-content");
    const courses = await api("/api/courses");
    const isProf = CURRENT_USER.role === "enseignant" || CURRENT_USER.role === "admin";

    let html = `<h2>${isProf ? "Gestion des Cours" : "Catalogue des Cours"}</h2>`;

    if (isProf) {
        html += `
        <div class="box-gray">
            <h3>Generer un cours complet automatiquement</h3>
            <p style="font-size:12.5px; margin-top:0;">Indiquez un sujet : la plateforme cree le cours, 2 chapitres et leurs quiz automatiquement.</p>
            <form onsubmit="generateCourse(event)" class="chat-input-row" style="margin-bottom:10px;">
                <input type="text" id="gen-course-topic" required placeholder="Ex: Securite des Reseaux, Deep Learning, Docker...">
                <button type="submit" id="gen-course-btn">
                    <span class="material-symbols-outlined icon">auto_awesome</span>
                    <span>Generer le cours</span>
                </button>
            </form>
            <button type="button" class="btn-white" style="font-size:12px;" onclick="toggleManualCourseForm()">+ Ou creer un cours manuellement</button>
            <form id="manual-course-form" class="hidden" onsubmit="createCourse(event)" style="margin-top:12px; border-top:1px dashed #111; padding-top:10px;">
                <label>Code du module :</label>
                <input type="text" id="c-code" required placeholder="ex: RES-M2-04">
                <label>Titre du cours :</label>
                <input type="text" id="c-titre" required placeholder="ex: Securite des Reseaux">
                <label>Description :</label>
                <textarea id="c-desc" rows="2" required placeholder="Resume du cours..."></textarea>
                <button type="submit">Enregistrer le cours</button>
            </form>
        </div>`;
    }

    html += `<div class="grid-cards">`;
    for (const c of courses) {
        let statusHtml = "";
        let btnHtml = "";

        if (CURRENT_USER.role === "etudiant") {
            if (c.inscrit) {
                statusHtml = `
                    <span class="badge-black">INSCRIT</span> · Progression : <strong>${c.progression}%</strong>
                    <div class="progress-bar"><div class="progress-fill" style="width:${c.progression}%"></div></div>`;
                btnHtml = `<button onclick="openCourse(${c.id}, '${escapeQuotes(c.titre)}')">Ouvrir les lecons</button>`;
            } else {
                statusHtml = `<span class="badge">NON INSCRIT</span>`;
                btnHtml = `<button class="btn-white" onclick="enrollCourse(${c.id})">S'inscrire</button>`;
            }
        } else {
            statusHtml = `<span class="badge">${c.nb_etudiants} etudiant(s) inscrit(s)</span>`;
            btnHtml = `<button onclick="openCourse(${c.id}, '${escapeQuotes(c.titre)}')">Gerer les lecons</button>`;
        }

        html += `
        <div class="card">
            <div>
                <div class="card-header">
                    <div class="card-top-row">
                        <span class="badge">${c.code}</span>
                        <span style="font-size:12px; color:#5f6368;">${c.nb_lecons} lecon(s)</span>
                    </div>
                    <h3 style="margin-top:8px; margin-bottom:0;">${c.titre}</h3>
                </div>
                <p style="font-size:13px; margin:8px 0;">${c.description}</p>
                <p style="font-size:12px; color:#5f6368;">Enseignant : <strong>${c.prof_nom}</strong></p>
            </div>
            <div>
                <div style="margin-top:10px;">${statusHtml}</div>
                <div class="card-footer">
                    ${btnHtml}
                </div>
            </div>
        </div>`;
    }
    html += `</div>`;
    content.innerHTML = html;
}

function toggleManualCourseForm() {
    document.getElementById("manual-course-form")?.classList.toggle("hidden");
}

async function generateCourse(e) {
    e.preventDefault();
    const input = document.getElementById("gen-course-topic");
    const btn = document.getElementById("gen-course-btn");
    const topic = input.value.trim();
    if (!topic) return;

    btn.disabled = true;
    btn.textContent = "Generation en cours...";
    try {
        const res = await api("/api/courses/generate", "POST", { topic });
        showFlash(res.message);
        await renderCoursesPage();
    } catch (err) {
        alert(err.message);
    } finally {
        if (btn) {
            btn.disabled = false;
            btn.textContent = "Generer le cours";
        }
    }
}

async function createCourse(e) {
    e.preventDefault();
    try {
        await api("/api/courses", "POST", {
            code: document.getElementById("c-code").value,
            titre: document.getElementById("c-titre").value,
            description: document.getElementById("c-desc").value,
        });
        showFlash("Nouveau cours ajoute.");
        renderCoursesPage();
    } catch (err) {
        alert(err.message);
    }
}

async function enrollCourse(courseId) {
    try {
        await api(`/api/courses/${courseId}/enroll`, "POST");
        showFlash("Vous etes maintenant inscrit a ce cours.");
        renderCoursesPage();
    } catch (err) {
        alert(err.message);
    }
}

function openCourse(id, titre) {
    SELECTED_COURSE = { id, titre };
    CURRENT_TAB = "lessons";
    renderLessonsPage();
}

async function renderLessonsPage() {
    const content = document.getElementById("page-content");
    const lessons = await api(`/api/courses/${SELECTED_COURSE.id}/lessons`);
    const isProf = CURRENT_USER.role === "enseignant" || CURRENT_USER.role === "admin";

    let html = `
        <p><button class="btn-white" onclick="switchTab('courses')"><span class="material-symbols-outlined icon">arrow_back</span><span>Retour aux cours</span></button></p>
        <h2>Cours : ${SELECTED_COURSE.titre}</h2>
    `;

    if (isProf) {
        html += `
        <div class="box-gray">
            <h3><span class="material-symbols-outlined icon">auto_awesome</span><span>Generer une lecon et son quiz automatiquement</span></h3>
            <form onsubmit="generateLesson(event)" class="chat-input-row" style="margin-bottom:10px;">
                <input type="text" id="gen-lesson-topic" required placeholder="Sujet du chapitre (ex: Les arbres de decision, Protocole HTTPS...)">
                <button type="submit" id="gen-lesson-btn"><span class="material-symbols-outlined icon">auto_awesome</span><span>Generer lecon + quiz</span></button>
            </form>
            <button type="button" class="btn-white" style="font-size:12px;" onclick="toggleManualLessonForm()">+ Ou ajouter manuellement</button>
            <form id="manual-lesson-form" class="hidden" onsubmit="createLesson(event)" style="margin-top:12px; border-top:1px dashed #111; padding-top:10px;">
                <label>Titre de la lecon :</label>
                <input type="text" id="l-titre" required placeholder="ex: Chapitre 3 : Les Tests Unitaires">
                <label>Contenu du cours :</label>
                <textarea id="l-contenu" rows="3" required placeholder="Texte de la lecon..."></textarea>
                <label>Question du Quiz (optionnel) :</label>
                <input type="text" id="l-q" placeholder="Question de verification...">
                <label>Option A :</label>
                <input type="text" id="l-a" placeholder="Reponse A">
                <label>Option B :</label>
                <input type="text" id="l-b" placeholder="Reponse B">
                <label>Option C :</label>
                <input type="text" id="l-c" placeholder="Reponse C">
                <label>Bonne reponse :</label>
                <select id="l-correct">
                    <option value="A">Option A</option>
                    <option value="B">Option B</option>
                    <option value="C">Option C</option>
                </select>
                <button type="submit">Enregistrer la lecon</button>
            </form>
        </div>`;
    }

    if (lessons.length === 0) {
        html += `<div class="box">Aucune lecon disponible dans ce cours pour le moment.</div>`;
    }

    for (const l of lessons) {
        html += `<div class="box">
            <h3>${l.titre} ${
                CURRENT_USER.role === "etudiant" && l.quiz_reussi
                    ? '<span class="badge-black">VALIDE</span>'
                    : ""
            }</h3>
            <p style="white-space: pre-line;">${l.contenu}</p>`;

        if (l.quiz_question) {
            html += `<div class="box-gray">
                <strong>Quiz de validation :</strong> ${l.quiz_question}<br><br>`;

            if (CURRENT_USER.role === "etudiant") {
                html += `
                <label style="font-weight:normal;"><input type="radio" name="quiz-${l.id}" value="A"> A) ${l.quiz_opt_a}</label>
                <label style="font-weight:normal;"><input type="radio" name="quiz-${l.id}" value="B"> B) ${l.quiz_opt_b}</label>
                <label style="font-weight:normal;"><input type="radio" name="quiz-${l.id}" value="C"> C) ${l.quiz_opt_c}</label><br>
                <button id="quiz-btn-${l.id}" onclick="submitQuiz(${l.id})">Valider ma reponse</button>
                <div id="quiz-res-${l.id}" style="margin-top:10px;"></div>`;
            } else {
                html += `
                A) ${l.quiz_opt_a}<br>
                B) ${l.quiz_opt_b}<br>
                C) ${l.quiz_opt_c}<br><br>
                <span class="badge">Bonne reponse : ${l.quiz_correct}</span>`;
            }
            html += `</div>`;
        }

        html += `</div>`;
    }

    content.innerHTML = html;
}

function toggleManualLessonForm() {
    document.getElementById("manual-lesson-form")?.classList.toggle("hidden");
}

async function generateLesson(e) {
    e.preventDefault();
    const input = document.getElementById("gen-lesson-topic");
    const btn = document.getElementById("gen-lesson-btn");
    const topic = input.value.trim();
    if (!topic) return;

    btn.disabled = true;
    btn.textContent = "Generation...";
    try {
        const res = await api(`/api/courses/${SELECTED_COURSE.id}/lessons/generate`, "POST", { topic });
        showFlash(res.message);
        await renderLessonsPage();
    } catch (err) {
        alert(err.message);
    } finally {
        if (btn) {
            btn.disabled = false;
            btn.textContent = "Generer lecon + quiz";
        }
    }
}

async function createLesson(e) {
    e.preventDefault();
    try {
        await api(`/api/courses/${SELECTED_COURSE.id}/lessons`, "POST", {
            titre: document.getElementById("l-titre").value,
            contenu: document.getElementById("l-contenu").value,
            quiz_question: document.getElementById("l-q").value || null,
            quiz_opt_a: document.getElementById("l-a").value || null,
            quiz_opt_b: document.getElementById("l-b").value || null,
            quiz_opt_c: document.getElementById("l-c").value || null,
            quiz_correct: document.getElementById("l-correct").value,
        });
        showFlash("Lecon ajoutee au cours.");
        renderLessonsPage();
    } catch (err) {
        alert(err.message);
    }
}

async function submitQuiz(lessonId) {
    const selected = document.querySelector(`input[name="quiz-${lessonId}"]:checked`);
    if (!selected) {
        alert("Veuillez choisir une reponse (A, B ou C).");
        return;
    }
    const btn = document.getElementById(`quiz-btn-${lessonId}`);
    const resBox = document.getElementById(`quiz-res-${lessonId}`);
    btn.disabled = true;
    btn.textContent = "Verification...";

    try {
        const res = await api(`/api/lessons/${lessonId}/quiz`, "POST", {
            reponse: selected.value,
        });
        const statusTitle = res.reussi
            ? `<span class="badge-black">REUSSI</span> Progression du cours : <strong>${res.progression}%</strong>`
            : `<span class="badge">A REVOIR</span> Bonne reponse attendue : <strong>${res.bonne_reponse}</strong>`;

        resBox.innerHTML = `
            <div class="box" style="margin-bottom:0; padding:10px;">
                <div>${statusTitle}</div>
                <p style="margin:6px 0 0 0; font-size:13px;"><strong>Retour pedagogique :</strong> ${escapeHtml(res.feedback)}</p>
            </div>`;
    } catch (err) {
        alert(err.message);
    } finally {
        btn.disabled = false;
        btn.textContent = "Valider ma reponse";
    }
}

async function renderProgressPage() {
    const content = document.getElementById("page-content");
    const rows = await api("/api/progress");

    if (CURRENT_USER.role === "etudiant") {
        let html = `<h2>Mon Suivi d'Apprentissage</h2>`;
        if (rows.length === 0) {
            html += `<div class="box">Vous n'etes inscrit a aucun cours.</div>`;
        } else {
            html += `<table>
                <thead><tr><th>Code</th><th>Cours</th><th>Quiz Valides</th><th>Progression</th></tr></thead>
                <tbody>`;
            for (const r of rows) {
                html += `<tr>
                    <td>${r.code}</td>
                    <td>${r.titre}</td>
                    <td>${r.quiz_reussis}</td>
                    <td>${r.progression}%
                        <div class="progress-bar"><div class="progress-fill" style="width:${r.progression}%"></div></div>
                    </td>
                </tr>`;
            }
            html += `</tbody></table>`;
        }
        content.innerHTML = html;
    } else {
        let html = `<h2>Suivi Global de la Classe</h2>
        <table>
            <thead><tr><th>Etudiant</th><th>Code</th><th>Cours</th><th>Progression</th></tr></thead>
            <tbody>`;
        for (const r of rows) {
            html += `<tr>
                <td>${r.etudiant_nom}</td>
                <td>${r.code}</td>
                <td>${r.titre}</td>
                <td>${r.progression}%</td>
            </tr>`;
        }
        html += `</tbody></table>`;
        content.innerHTML = html;
    }
}

async function renderAssignmentsPage() {
    const content = document.getElementById("page-content");
    const assignments = await api("/api/assignments");
    const courses = await api("/api/courses");
    const isProf = CURRENT_USER.role === "enseignant" || CURRENT_USER.role === "admin";

    let html = `<h2>${isProf ? "Gestion des Devoirs & Corrections" : "Mes Devoirs a Rendre"}</h2>`;

    if (isProf) {
        html += `
        <div class="box-gray">
            <h3>Creer un nouveau devoir</h3>
            <form onsubmit="createAssignment(event)">
                <label>Cours concerne :</label>
                <select id="a-course">
                    ${courses.map((c) => `<option value="${c.id}">${c.code} - ${c.titre}</option>`).join("")}
                </select>
                <label>Titre du devoir :</label>
                <input type="text" id="a-titre" required placeholder="ex: TP 3 : Requetes SQL">
                <label>Consigne :</label>
                <textarea id="a-desc" rows="2" required placeholder="Details du travail demande..."></textarea>
                <label>Date limite :</label>
                <input type="date" id="a-date" required value="2026-12-30">
                <button type="submit">Publier le devoir</button>
            </form>
        </div>`;
    }

    for (const a of assignments) {
        html += `<div class="box">
            <h3>[${a.course_code}] ${a.titre}</h3>
            <p>${a.description}</p>
            <p><small>Date limite : <strong>${a.date_limite}</strong></small></p>`;

        if (CURRENT_USER.role === "etudiant") {
            const sub = a.ma_soumission;
            if (sub) {
                html += `<div class="box-gray">
                    <strong>Votre depot :</strong> ${sub.contenu}<br>
                    <strong>Note :</strong> ${sub.note !== null ? sub.note + " / 20" : "En attente de correction"}<br>
                    ${sub.commentaire ? `<strong>Remarque prof :</strong> ${sub.commentaire}` : ""}
                </div>`;
            }
            html += `
                <textarea id="sub-${a.id}" rows="2" placeholder="Collez votre lien GitHub ou votre reponse ici...">${sub ? sub.contenu : ""}</textarea>
                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                    <button onclick="submitAssignment(${a.id})">${sub ? "Modifier mon depot" : "Deposer le devoir"}</button>
                    <button type="button" class="btn-white" id="tips-btn-${a.id}" onclick="askAssignmentTips(${a.id})">
                        <span class="material-symbols-outlined icon">lightbulb</span>
                        <span>Obtenir des conseils sur mon travail</span>
                    </button>
                </div>
                <div id="tips-box-${a.id}" class="hidden box-gray" style="margin-top:10px; font-size:13px; white-space:pre-line;"></div>
            `;
        } else {
            html += `<button onclick="loadSubmissions(${a.id})">Voir et noter les soumissions (${a.nb_soumissions})</button>
                     <div id="subs-box-${a.id}" style="margin-top:10px;"></div>`;
        }
        html += `</div>`;
    }

    content.innerHTML = html;
}

async function askAssignmentTips(assignmentId) {
    const draft = document.getElementById(`sub-${assignmentId}`).value.trim();
    const btn = document.getElementById(`tips-btn-${assignmentId}`);
    const box = document.getElementById(`tips-box-${assignmentId}`);
    btn.disabled = true;
    btn.textContent = "Analyse en cours...";

    try {
        const res = await api(`/api/assignments/${assignmentId}/tips`, "POST", { draft });
        box.innerHTML = `<strong>Conseils pedagogiques :</strong><br>${escapeHtml(res.tips)}`;
        box.classList.remove("hidden");
    } catch (err) {
        alert(err.message);
    } finally {
        btn.disabled = false;
        btn.textContent = "Obtenir des conseils sur mon travail";
    }
}

async function createAssignment(e) {
    e.preventDefault();
    try {
        await api("/api/assignments", "POST", {
            course_id: Number(document.getElementById("a-course").value),
            titre: document.getElementById("a-titre").value,
            description: document.getElementById("a-desc").value,
            date_limite: document.getElementById("a-date").value,
        });
        showFlash("Devoir publie.");
        renderAssignmentsPage();
    } catch (err) {
        alert(err.message);
    }
}

async function submitAssignment(assignmentId) {
    const contenu = document.getElementById(`sub-${assignmentId}`).value.trim();
    if (!contenu) return alert("Veuillez saisir votre reponse ou lien.");
    try {
        await api(`/api/assignments/${assignmentId}/submit`, "POST", { contenu });
        showFlash("Devoir depose avec succes.");
        renderAssignmentsPage();
    } catch (err) {
        alert(err.message);
    }
}

async function loadSubmissions(assignmentId) {
    const box = document.getElementById(`subs-box-${assignmentId}`);
    const subs = await api(`/api/assignments/${assignmentId}/submissions`);
    if (subs.length === 0) {
        box.innerHTML = "<p>Aucune soumission recue pour le moment.</p>";
        return;
    }

    let html = `<table>
        <thead><tr><th>Etudiant</th><th>Contenu rendu</th><th>Note / 20</th><th>Commentaire</th><th>Action</th></tr></thead>
        <tbody>`;
    for (const s of subs) {
        html += `<tr>
            <td>${s.etudiant_nom}<br><small>${s.etudiant_email}</small></td>
            <td>${s.contenu}</td>
            <td><input type="number" step="0.5" min="0" max="20" id="note-${s.id}" value="${s.note !== null ? s.note : ""}" style="width:70px;"></td>
            <td><input type="text" id="comm-${s.id}" value="${s.commentaire || ""}" placeholder="Remarque..."></td>
            <td><button onclick="gradeSubmission(${s.id}, ${assignmentId})">Noter</button></td>
        </tr>`;
    }
    html += `</tbody></table>`;
    box.innerHTML = html;
}

async function gradeSubmission(subId, assignmentId) {
    const note = parseFloat(document.getElementById(`note-${subId}`).value);
    const commentaire = document.getElementById(`comm-${subId}`).value;
    if (isNaN(note)) return alert("Entrez une note valide entre 0 et 20.");
    try {
        await api(`/api/submissions/${subId}/grade`, "POST", { note, commentaire });
        showFlash("Note enregistree.");
        loadSubmissions(assignmentId);
    } catch (err) {
        alert(err.message);
    }
}

async function renderForumPage() {
    const content = document.getElementById("page-content");
    const messages = await api("/api/messages");
    const courses = await api("/api/courses");
    const isProf = CURRENT_USER.role === "enseignant" || CURRENT_USER.role === "admin";

    let html = `<h2>Forum d'Interactions Enseignant - Etudiant</h2>`;

    if (CURRENT_USER.role === "etudiant") {
        html += `
        <div class="box-gray">
            <h3>Poser une question a l'enseignant</h3>
            <form onsubmit="postMessage(event)">
                <label>Cours :</label>
                <select id="m-course">
                    ${courses.map((c) => `<option value="${c.id}">${c.code} - ${c.titre}</option>`).join("")}
                </select>
                <label>Votre question :</label>
                <textarea id="m-question" rows="2" required placeholder="Ecrivez votre question ici..."></textarea>
                <button type="submit">Envoyer la question</button>
            </form>
        </div>`;
    }

    for (const m of messages) {
        html += `<div class="box">
            <p><span class="badge">${m.course_code}</span> <strong>${m.auteur_nom}</strong> a demande :</p>
            <p>${m.question}</p>`;

        if (m.reponse_prof) {
            html += `<div class="box-gray"><strong>Reponse de l'enseignant :</strong><br>${m.reponse_prof}</div>`;
        } else if (isProf) {
            html += `
                <textarea id="rep-${m.id}" rows="2" placeholder="Rediger la reponse..."></textarea>
                <button onclick="replyMessage(${m.id})">Publier la reponse</button>`;
        } else {
            html += `<p><em>En attente de reponse de l'enseignant...</em></p>`;
        }
        html += `</div>`;
    }

    content.innerHTML = html;
}

async function postMessage(e) {
    e.preventDefault();
    try {
        await api("/api/messages", "POST", {
            course_id: Number(document.getElementById("m-course").value),
            question: document.getElementById("m-question").value,
        });
        showFlash("Question publiee sur le forum.");
        renderForumPage();
    } catch (err) {
        alert(err.message);
    }
}

async function replyMessage(msgId) {
    const rep = document.getElementById(`rep-${msgId}`).value.trim();
    if (!rep) return alert("Veuillez ecrire une reponse.");
    try {
        await api(`/api/messages/${msgId}/reply`, "POST", { reponse_prof: rep });
        showFlash("Reponse publiee.");
        renderForumPage();
    } catch (err) {
        alert(err.message);
    }
}

async function renderStudentsPage() {
    const content = document.getElementById("page-content");
    const students = await api("/api/students");
    const courses = await api("/api/courses");

    let html = `<h2>Liste et Inscription des Etudiants</h2>
    <div class="box-gray">
        <h3>Ajouter un nouvel etudiant</h3>
        <form onsubmit="addStudent(event)">
            <label>Nom complet :</label>
            <input type="text" id="s-nom" required placeholder="ex: Mohamed Amine">
            <label>Email :</label>
            <input type="email" id="s-email" required placeholder="ex: mohamed@univ.dz">
            <label>Inscrire directement au cours :</label>
            <select id="s-course">
                <option value="">-- Aucun pour l'instant --</option>
                ${courses.map((c) => `<option value="${c.id}">${c.code} - ${c.titre}</option>`).join("")}
            </select>
            <button type="submit">Ajouter l'etudiant (mot de passe : 123456)</button>
        </form>
    </div>
    <table>
        <thead><tr><th>ID</th><th>Nom</th><th>Email</th><th>Cours inscrits</th><th>Progression moyenne</th><th>Moyenne devoirs</th></tr></thead>
        <tbody>`;

    for (const s of students) {
        html += `<tr>
            <td>${s.id}</td>
            <td><strong>${s.nom}</strong></td>
            <td>${s.email}</td>
            <td>${s.nb_cours}</td>
            <td>${s.prog_moyenne !== null ? s.prog_moyenne + "%" : "0%"}</td>
            <td>${s.note_moyenne !== null ? s.note_moyenne + " / 20" : "-"}</td>
        </tr>`;
    }
    html += `</tbody></table>`;
    content.innerHTML = html;
}

async function addStudent(e) {
    e.preventDefault();
    const courseVal = document.getElementById("s-course").value;
    try {
        await api("/api/students", "POST", {
            nom: document.getElementById("s-nom").value,
            email: document.getElementById("s-email").value,
            course_id: courseVal ? Number(courseVal) : null,
        });
        showFlash("Etudiant ajoute avec succes.");
        renderStudentsPage();
    } catch (err) {
        alert(err.message);
    }
}

async function renderAdminPage() {
    const content = document.getElementById("page-content");
    const stats = await api("/api/admin/stats");

    let html = `<h2>Administration de la Plateforme</h2>
    <table>
        <thead>
            <tr>
                <th>Etudiants</th>
                <th>Enseignants</th>
                <th>Cours</th>
                <th>Lecons</th>
                <th>Devoirs</th>
                <th>Questions Forum</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>${stats.nb_etudiants}</strong></td>
                <td><strong>${stats.nb_enseignants}</strong></td>
                <td><strong>${stats.nb_cours}</strong></td>
                <td><strong>${stats.nb_lecons}</strong></td>
                <td><strong>${stats.nb_devoirs}</strong></td>
                <td><strong>${stats.nb_messages}</strong></td>
            </tr>
        </tbody>
    </table>

    <h3>Liste complete des utilisateurs</h3>
    <table>
        <thead><tr><th>ID</th><th>Nom</th><th>Email</th><th>Role</th></tr></thead>
        <tbody>`;

    for (const u of stats.utilisateurs) {
        html += `<tr>
            <td>${u.id}</td>
            <td>${u.nom}</td>
            <td>${u.email}</td>
            <td><span class="badge">${u.role.toUpperCase()}</span></td>
        </tr>`;
    }
    html += `</tbody></table>`;
    content.innerHTML = html;
}

async function renderChatPage() {
    const content = document.getElementById("page-content");
    const courses = await api("/api/courses");

    let html = `
    <h2>Tuteur Pedagogique</h2>
    <div class="box">
        <label>Choisir un cours pour contextualiser l'aide :</label>
        <select id="chat-course">
            <option value="">-- Question generale --</option>
            ${courses.map((c) => `<option value="${c.code} : ${c.titre}">${c.code} - ${c.titre}</option>`).join("")}
        </select>

        <div class="quick-prompts">
            <button type="button" class="btn-white" onclick="useQuickPrompt('Explique-moi la difference entre GET et POST simplement.')">Difference GET vs POST</button>
            <button type="button" class="btn-white" onclick="useQuickPrompt('C est quoi une cle etrangere en SQL ?')">Cle etrangere SQL</button>
            <button type="button" class="btn-white" onclick="useQuickPrompt('Donne-moi un conseil pour reviser efficacement mes chapitres.')">Conseil de revision</button>
        </div>

        <div id="chat-window" class="chat-window">
            ${renderChatMessagesHtml()}
        </div>

        <form class="chat-input-row" onsubmit="sendChatMessage(event)">
            <input type="text" id="chat-input" required placeholder="Posez votre question ou demandez un conseil...">
            <button type="submit" id="chat-send-btn"><span class="material-symbols-outlined icon">send</span><span>Envoyer</span></button>
            <button type="button" class="btn-white" onclick="clearChat()"><span class="material-symbols-outlined icon">delete</span><span>Effacer</span></button>
        </form>
    </div>`;

    content.innerHTML = html;
    scrollChatToBottom();
}

function renderChatMessagesHtml() {
    return CHAT_HISTORY.map((m) => {
        const isUser = m.sender === "user";
        return `
        <div class="chat-msg ${isUser ? "chat-user" : "chat-bot"}">
            <div class="chat-meta">${isUser ? CURRENT_USER.nom : "Tuteur"}</div>
            <div>${escapeHtml(m.text)}</div>
        </div>`;
    }).join("");
}

function scrollChatToBottom() {
    const win = document.getElementById("chat-window");
    if (win) win.scrollTop = win.scrollHeight;
}

function useQuickPrompt(text) {
    const input = document.getElementById("chat-input");
    if (input) {
        input.value = text;
        input.focus();
    }
}

function clearChat() {
    CHAT_HISTORY = [
        {
            sender: "bot",
            text: "Conversation reinitialisee. Comment puis-je vous aider dans vos cours ?"
        }
    ];
    const win = document.getElementById("chat-window");
    if (win) win.innerHTML = renderChatMessagesHtml();
}

async function sendChatMessage(e) {
    e.preventDefault();
    const input = document.getElementById("chat-input");
    const btn = document.getElementById("chat-send-btn");
    const courseCtx = document.getElementById("chat-course")?.value || null;
    const msg = input.value.trim();
    if (!msg) return;

    CHAT_HISTORY.push({ sender: "user", text: msg });
    input.value = "";
    btn.disabled = true;
    btn.textContent = "Reflexion...";

    const win = document.getElementById("chat-window");
    win.innerHTML = renderChatMessagesHtml();
    scrollChatToBottom();

    try {
        const res = await api("/api/chat", "POST", {
            message: msg,
            course_context: courseCtx,
            history: CHAT_HISTORY.slice(0, -1),
        });
        CHAT_HISTORY.push({ sender: "bot", text: res.reply });
    } catch (err) {
        CHAT_HISTORY.push({ sender: "bot", text: "Erreur : " + err.message });
    } finally {
        btn.disabled = false;
        btn.textContent = "Envoyer";
        win.innerHTML = renderChatMessagesHtml();
        scrollChatToBottom();
    }
}

function escapeQuotes(str) {
    return str.replace(/'/g, "\\'");
}

function escapeHtml(str) {
    return String(str || "")
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;");
}

window.onload = async () => {
    const params = new URLSearchParams(window.location.search);
    const demo = params.get("demo");
    if (demo === "etudiant") return await doLogin("etudiant@univ.dz", "123456");
    if (demo === "prof") return await doLogin("prof@univ.dz", "123456");
    if (demo === "admin") return await doLogin("admin@univ.dz", "123456");
    if (TOKEN) {
        try {
            CURRENT_USER = await api("/api/me");
            startApp();
        } catch (e) {
            localStorage.removeItem("edusimple_token");
            TOKEN = null;
        }
    }
};
