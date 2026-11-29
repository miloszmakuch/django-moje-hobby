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