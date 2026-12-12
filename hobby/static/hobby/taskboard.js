// TaskBoard – frontend komunikujący się z API Django przez fetch() i JSON.

const API_URL = '/api/tasks/';

let tasks = [];            // aktualna lista zadań pobrana z backendu
let currentFilter = 'all'; // 'all' | 'active' | 'completed'

const form = document.getElementById('task-form');
const input = document.getElementById('task-input');
const list = document.getElementById('task-list');
const messageBox = document.getElementById('message');
const countTotal = document.getElementById('count-total');
const countCompleted = document.getElementById('count-completed');
const filterButtons = document.querySelectorAll('.filter-btn');


// ---------- Pomocnicze ----------

function getCookie(name) {
    const cookies = document.cookie ? document.cookie.split('; ') : [];
    for (const cookie of cookies) {
        const [key, ...rest] = cookie.split('=');
        if (key === name) {
            return decodeURIComponent(rest.join('='));
        }
    }
    return null;
}

function showMessage(text) {
    messageBox.textContent = text;   // textContent – bez ryzyka XSS
    messageBox.hidden = false;
}

function clearMessage() {
    messageBox.textContent = '';
    messageBox.hidden = true;
}

// Wspólna funkcja do żądań. Fetch nie odrzuca obietnicy przy 4xx/5xx,
// więc sprawdzamy response.ok i rzucamy własny błąd z komunikatem z API.
async function apiRequest(url, options = {}) {
    const headers = { 'Content-Type': 'application/json' };
    const method = (options.method || 'GET').toUpperCase();
    if (method !== 'GET') {
        headers['X-CSRFToken'] = getCookie('csrftoken');
    }

    const response = await fetch(url, { ...options, headers });

    let data = null;
    try {
        data = await response.json();
    } catch (e) {
        // odpowiedź bez JSON-a (np. błąd serwera) – obsłużymy niżej
    }

    if (!response.ok) {
        const message = (data && data.error) || `Błąd serwera (${response.status}).`;
        throw new Error(message);
    }
    return data;
}


// ---------- Pobieranie ----------

async function loadTasks() {
    try {
        tasks = await apiRequest(API_URL);
        renderTasks();
    } catch (error) {
        showMessage(error.message || 'Nie udało się pobrać zadań.');
    }
}


// ---------- Renderowanie ----------

function getVisibleTasks() {
    if (currentFilter === 'active') {
        return tasks.filter(task => !task.completed);
    }
    if (currentFilter === 'completed') {
        return tasks.filter(task => task.completed);
    }
    return tasks;
}

function createTaskElement(task) {
    const li = document.createElement('li');
    li.className = 'task-item' + (task.completed ? ' completed' : '');

    const title = document.createElement('span');
    title.className = 'task-title';
    title.textContent = task.title;

    const toggleBtn = document.createElement('button');
    toggleBtn.type = 'button';
    toggleBtn.textContent = task.completed ? 'Przywróć' : 'Ukończ';
    toggleBtn.addEventListener('click', () => toggleTask(task.id, !task.completed));

    const deleteBtn = document.createElement('button');
    deleteBtn.type = 'button';
    deleteBtn.className = 'delete-btn';
    deleteBtn.textContent = 'Usuń';
    deleteBtn.addEventListener('click', () => deleteTask(task.id));

    li.append(title, toggleBtn, deleteBtn);
    return li;
}

function renderTasks() {
    list.replaceChildren();

    const visible = getVisibleTasks();
    if (visible.length === 0) {
        const empty = document.createElement('li');
        empty.className = 'task-empty';
        empty.textContent = 'Brak zadań do wyświetlenia.';
        list.appendChild(empty);
    } else {
        visible.forEach(task => list.appendChild(createTaskElement(task)));
    }

    updateCounters();
}

function updateCounters() {
    countTotal.textContent = tasks.length;
    countCompleted.textContent = tasks.filter(task => task.completed).length;
}


// ---------- Operacje na zadaniach ----------

async function addTask(title) {
    try {
        await apiRequest(API_URL, {
            method: 'POST',
            body: JSON.stringify({ title }),
        });
        await loadTasks();   // odśwież widok po sukcesie
        form.reset();
        clearMessage();
    } catch (error) {
        showMessage(error.message);
    }
}

async function toggleTask(id, completed) {
    try {
        await apiRequest(`${API_URL}${id}/`, {
            method: 'PATCH',
            body: JSON.stringify({ completed }),
        });
        clearMessage();
        await loadTasks();
    } catch (error) {
        showMessage(error.message);
    }
}

async function deleteTask(id) {
    try {
        await apiRequest(`${API_URL}${id}/`, { method: 'DELETE' });
        clearMessage();
        await loadTasks();
    } catch (error) {
        showMessage(error.message);
    }
}


// ---------- Filtry ----------

function setFilter(filter) {
    currentFilter = filter;
    filterButtons.forEach(btn => {
        btn.classList.toggle('active', btn.dataset.filter === filter);
    });
    renderTasks();
}


// ---------- Zdarzenia ----------

form.addEventListener('submit', event => {
    event.preventDefault();
    const title = input.value.trim();
    if (title === '') {
        showMessage('Treść zadania nie może być pusta.');
        return;
    }
    addTask(title);
});

filterButtons.forEach(btn => {
    btn.addEventListener('click', () => setFilter(btn.dataset.filter));
});

loadTasks();
