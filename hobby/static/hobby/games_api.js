// Laboratorium 4 – pobieranie gier z API Django przez fetch() i wyświetlanie w DOM.

const GAMES_API_URL = '/api/games/';

const apiButton = document.getElementById('api-load-btn');
const apiFilter = document.getElementById('api-filter');
const apiLoading = document.getElementById('api-loading');
const apiMessage = document.getElementById('api-message');
const apiResults = document.getElementById('api-results');

function setLoading(isLoading) {
    apiLoading.hidden = !isLoading;
    apiButton.disabled = isLoading;
}

function showApiMessage(text) {
    apiMessage.textContent = text;
    apiMessage.hidden = false;
}

function clearApiMessage() {
    apiMessage.textContent = '';
    apiMessage.hidden = true;
}

function buildUrl() {
    const completed = apiFilter.value;
    return completed ? `${GAMES_API_URL}?completed=${completed}` : GAMES_API_URL;
}

async function fetchGames() {
    let response;
    try {
        response = await fetch(buildUrl());
    } catch (networkError) {
        throw new Error('Brak połączenia z serwerem. Sprawdź internet i spróbuj ponownie.');
    }

    if (!response.ok) {
        let details = '';
        try {
            const errorData = await response.json();
            if (errorData.error) {
                details = ` ${errorData.error}`;
            }
        } catch (e) {

        }
        throw new Error(`Serwer zwrócił błąd (HTTP ${response.status}).${details}`);
    }

    try {
        return await response.json();
    } catch (parseError) {
        throw new Error('Serwer zwrócił niepoprawne dane (to nie jest JSON).');
    }
}

function createInfoLine(label, value) {
    const p = document.createElement('p');
    const strong = document.createElement('strong');
    strong.textContent = `${label}: `;
    p.appendChild(strong);
    p.appendChild(document.createTextNode(value));
    return p;
}

function createGameElement(game) {
    const article = document.createElement('article');
    article.className = 'api-item' + (game.completed ? ' api-item-completed' : '');

    const title = document.createElement('h3');
    title.textContent = game.title;

    article.append(
        title,
        createInfoLine('Gatunek', game.genre),
        createInfoLine('Platforma', game.platform),
        createInfoLine('Rok wydania', String(game.release_year)),
        createInfoLine('Status', game.completed ? 'Ukończona' : 'Nieukończona'),
    );
    return article;
}

function renderGames(items) {
    apiResults.replaceChildren();

    if (items.length === 0) {
        showApiMessage('Brak gier spełniających wybrane kryteria.');
        return;
    }
    items.forEach(game => apiResults.appendChild(createGameElement(game)));
}

async function loadGames() {
    clearApiMessage();
    apiResults.replaceChildren();
    setLoading(true);

    try {
        const data = await fetchGames();
        renderGames(data.items);
    } catch (error) {
        showApiMessage(error.message);
    } finally {
        setLoading(false);
    }
}

apiButton.addEventListener('click', loadGames);
