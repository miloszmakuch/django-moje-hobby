# Moje Hobby - Gry komputerowe

Aplikacja internetowa napisana w frameworku Django (Laboratorium 1 i 2), prezentująca moje zainteresowanie grami komputerowymi. Projekt wykorzystuje routing z nazwanymi adresami URL, widoki, dziedziczenie szablonów HTML, własny arkusz CSS (Flexbox) oraz bazę danych SQLite obsługiwaną przez Django ORM i panel administracyjny.

## Funkcjonalności
- Strona główna (`/`) oraz podstrona informacyjna (`/about/`).
- Galeria gier (`/gallery/`) pobierająca rekordy z bazy danych przez ORM, sortująca je według statusu ukończenia i tytułu oraz wyświetlająca łączną liczbę zapisanych gier.
- Dynamiczna strona szczegółów wybranej gry (`/gallery/<id>/`) prezentująca pełne informacje oraz obsługująca błąd `404 Not Found` dla nieistniejących identyfikatorów.
- Panel administracyjny Django (`/admin/`) do dodawania i edycji gier.

## Model bazy danych (`Game`)
Model zdefiniowany w pliku `hobby/models.py` reprezentuje pojedynczą grę komputerową i zawiera następujące pola:
- `title` (`CharField`, maks. 120 znaków) – tytuł gry,
- `genre` (`CharField`, maks. 60 znaków) – gatunek gry,
- `platform` (`CharField`, maks. 60 znaków) – platforma (np. PC, PS5),
- `release_year` (`IntegerField`) – rok wydania,
- `description` (`TextField`) – szczegółowy opis gry,
- `completed` (`BooleanField`, domyślnie `False`) – informacja logiczna, czy gra została ukończona.

Model zawiera metodę `__str__`, która wyświetla obiekty w czytelnej postaci `Tytuł (Rok wydania)`.

## Jak uruchomić projekt
1. Upewnij się, że masz zainstalowanego Pythona oraz framework Django.
2. Pobierz i rozpakuj pliki projektu (projekt zawiera już plik bazy `db.sqlite3` z przykładowymi rekordami oraz pliki migracji).
3. Otwórz terminal i przejdź do głównego katalogu projektu (tam, gdzie znajduje się plik `manage.py`).
4. *(Opcjonalnie)* Zastosuj migracje komendą:
   `python manage.py migrate`
5. Uruchom serwer deweloperski wpisując komendę:
   `python manage.py runserver`
6. Otwórz przeglądarkę internetową i wejdź pod adres: `http://127.0.0.1:8000/` (panel administratora dostępny jest pod `/admin/`).

## Laboratorium 3 – TaskBoard (`/taskboard/`)
Lista zadań zarządzana przez JavaScript i API Django, bez przeładowywania strony.
- Model `Task` (`title`, `completed`, `created_at`).
- API: `GET` i `POST /api/tasks/`, `PATCH` i `DELETE /api/tasks/<id>/` (JSON, kody HTTP 200/201/400/404, ochrona CSRF).
- Interfejs: dodawanie, oznaczanie jako ukończone/aktywne, usuwanie, filtry (wszystkie / aktywne / ukończone) oraz liczniki zadań.
- Kod: `hobby/static/hobby/taskboard.js`, szablon `hobby/templates/hobby/taskboard.html`.

## Laboratorium 4 – API gier + fetch() (`/gallery/`)
Na stronie galerii znajduje się sekcja „Gry pobrane z API”. Po kliknięciu przycisku **Wczytaj dane** JavaScript pobiera gry z endpointu Django i wstawia je do DOM bez przeładowania strony.

**Endpoint:** `GET /api/games/` – zwraca rekordy modelu `Game` pobrane przez ORM, w formacie:
```json
{
  "count": 1,
  "items": [
    {"id": 1, "title": "Wiedźmin 3 Dziki Gon", "genre": "RPG", "platform": "PC", "release_year": 2015, "completed": true}
  ]
}
```
**Filtr:** parametr URL `completed`, np. `/api/games/?completed=true` lub `?completed=false`. Filtrowanie odbywa się w widoku Django przez ORM (`Game.objects.filter(...)`); użytkownik wybiera status z listy rozwijanej w interfejsie. Niepoprawna wartość parametru zwraca błąd HTTP 400, a brak rekordów – pustą listę `{"count": 0, "items": []}`.

**Obsługa błędów w interfejsie:** komunikat „Ładowanie danych...” (znika po sukcesie i po błędzie), osobne komunikaty dla braku połączenia, odpowiedzi HTTP z błędem oraz braku rekordów.

**Pliki:** widok `api_games` w `hobby/views.py`, adres w `hobby/urls.py`, sekcja w `hobby/templates/hobby/gallery.html`, skrypt `hobby/static/hobby/games_api.js`, style na końcu `hobby/static/hobby/style.css`.

**Jak dane trafiają z bazy do DOM:** kliknięcie przycisku → `fetch('/api/games/?completed=...')` → widok Django → ORM → baza SQLite → `JsonResponse` → `response.json()` → utworzenie elementów DOM (`createElement`, `textContent`) w obszarze wyników.

**Testy:** `python manage.py test`

## Zrzuty ekranu
W katalogu `zrzuty/`: strona po pobraniu danych, odpowiedź JSON endpointu oraz działanie filtra.
