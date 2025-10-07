from django.contrib import admin
from shop.models import Game, Genre, Review, Profile
# Register your models here.
admin.site.register(Game)
admin.site.register(Genre)
admin.site.register(Review)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'birth_date')