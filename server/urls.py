"""
URL configuration for server project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from shop.views import GameCreateView, GameListView, GenreListView, GameView, GenreView, ProfileView
from django.conf.urls.static import static
from server import settings
from accounts import urls

urlpatterns = [
    path("admin/", admin.site.urls),
    path("profile/<int:pk>/", ProfileView.as_view() , name="profile" ),
    path("", GameListView.as_view(), name="shop"),
    path("genres", GenreListView.as_view(), name="genres"),
    path("genre/<slug:slug>/", GenreView.as_view(), name="genre"),
    path("game/add/", GameCreateView.as_view(), name="game_add"),
    path("game/<slug:slug>/", GameView.as_view(), name="game"),
    path("accounts/", include(urls.urlpatterns)),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
