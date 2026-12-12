from django.shortcuts import render, get_object_or_404
import json

from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_http_methods

from .models import Game, Task

def home(request):
    context = {
        "hobby_name": "Gry komputerowe i e-sport",
        "description": "Wirtualne światy, wciągające fabuły i rywalizacja na najwyższym poziomie. Moim hobby od lat są gry komputerowe, które traktuję jako interaktywne medium łączące świetną rozrywkę z niesamowitymi opowieściami i strategią."
    }
    return render(request, 'hobby/home.html', context)

def about(request):
    return render(request, 'hobby/about.html')

def gallery(request):
    games = Game.objects.all().order_by('-completed', 'title')
    total_games = games.count()
    context = {
        'games': games,
        'total_games': total_games,
    }
    return render(request, 'hobby/gallery.html', context)


def game_detail(request, pk):
    game = get_object_or_404(Game, pk=pk)
    context = {
        'game': game,
    }
    return render(request, 'hobby/game_detail.html', context)


# ---------- TaskBoard ----------

MAX_TITLE_LENGTH = 200


def task_to_dict(task):
    return {
        'id': task.id,
        'title': task.title,
        'completed': task.completed,
        'created_at': task.created_at.isoformat(),
    }


def error_response(message, status):
    return JsonResponse({'error': message}, status=status)


def parse_json_body(request):
    """Zwraca slownik z JSON-a albo None, gdy dane sa niepoprawne."""
    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None
    return data if isinstance(data, dict) else None


@ensure_csrf_cookie
def taskboard(request):
    # ensure_csrf_cookie ustawia ciasteczko csrftoken, ktore czyta JavaScript
    return render(request, 'hobby/taskboard.html')


@require_http_methods(['GET', 'POST'])
def tasks_collection(request):
    if request.method == 'GET':
        tasks = Task.objects.all()
        return JsonResponse([task_to_dict(t) for t in tasks], safe=False)

    data = parse_json_body(request)
    if data is None:
        return error_response('Niepoprawny JSON.', 400)

    title = data.get('title')
    if not isinstance(title, str) or not title.strip():
        return error_response('Tresc zadania nie moze byc pusta.', 400)
    title = title.strip()
    if len(title) > MAX_TITLE_LENGTH:
        return error_response(
            f'Tresc zadania moze miec maksymalnie {MAX_TITLE_LENGTH} znakow.', 400)

    task = Task.objects.create(title=title)
    return JsonResponse(task_to_dict(task), status=201)


@require_http_methods(['PATCH', 'DELETE'])
def task_detail(request, pk):
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return error_response('Zadanie o podanym ID nie istnieje.', 404)

    if request.method == 'DELETE':
        task.delete()
        return JsonResponse({'deleted': pk})

    data = parse_json_body(request)
    if data is None:
        return error_response('Niepoprawny JSON.', 400)
    if not isinstance(data.get('completed'), bool):
        return error_response('Pole "completed" musi miec wartosc true lub false.', 400)

    task.completed = data['completed']
    task.save()
    return JsonResponse(task_to_dict(task))


# ---------- API gier (Laboratorium 4) ----------

def game_to_dict(game):
    return {
        'id': game.id,
        'title': game.title,
        'genre': game.genre,
        'platform': game.platform,
        'release_year': game.release_year,
        'completed': game.completed,
    }


@require_GET
def api_games(request):
    """Zwraca gry z bazy jako JSON. Filtr: /api/games/?completed=true|false"""
    games = Game.objects.all().order_by('-completed', 'title')

    completed = request.GET.get('completed')
    if completed is not None and completed != '':
        value = completed.lower()
        if value not in ('true', 'false'):
            return error_response('Parametr "completed" musi miec wartosc true lub false.', 400)
        games = games.filter(completed=(value == 'true'))

    items = [game_to_dict(game) for game in games]
    return JsonResponse({'count': len(items), 'items': items})
