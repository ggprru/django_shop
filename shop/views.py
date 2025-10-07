from django.http import HttpResponseForbidden, HttpResponseRedirect
from django.shortcuts import render
from shop.forms import GameForm, ReviewForm
from shop.models import Game, Genre
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import get_user_model


# Create your views here.
class GameListView(ListView):
    model = Game
    template_name = 'shop/shop.html'
    context_object_name = 'games'
    
class GameView(LoginRequiredMixin,DetailView):
    model = Game
    template_name = 'shop/game.html'
    context_object_name = 'game'

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = ReviewForm(request.POST, user=request.user)
        
        if form.is_valid():
            form.save(game=self.object)
            
        return HttpResponseRedirect(self.request.path) 
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = ReviewForm(user=self.request.user)
        return context

class GenreListView(ListView):
    model = Genre
    template_name = 'shop/genres.html'
    context_object_name = 'genres'

class GenreView(DetailView):
    model = Genre
    template_name = 'shop/genre.html'
    context_object_name = 'genre'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['games'] = self.object.games.all()
        return context


class GameCreateView(LoginRequiredMixin,CreateView):
    model = Game
    form_class = GameForm
    template_name = 'shop/game_form.html'
    success_url = '/'

class ProfileView(DetailView):
    model = get_user_model()
    template_name = 'shop/profile.html'
    context_object_name = 'profile'