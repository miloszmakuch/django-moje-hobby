from django.shortcuts import render, get_object_or_404
from .models import Game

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