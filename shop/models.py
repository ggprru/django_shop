from django.db import models
from django.contrib.auth.models import User

class Genre(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField()

    def __str__(self):
        return f"{self.name}"
    

class Game(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    description = models.CharField(max_length=200)
    slug = models.SlugField()
    image = models.ImageField()
    genres = models.ManyToManyField(Genre, related_name='games')
    # Отзывы будут доступны через обратную связь от модели Review
    # В шаблоне можно обратиться как game.review_set.all

    def __str__(self):
        return f"{self.name} - {self.price}р"
    

class Review(models.Model):
    game = models.ForeignKey(Game,on_delete=models.DO_NOTHING)
    text = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User,on_delete=models.DO_NOTHING)
    rating = models.IntegerField()


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)