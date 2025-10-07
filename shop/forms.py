from django import forms
from .models import Game, Review

class GameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = ['name', 'description', 'image', 'genres', 'slug', 'price']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'genres': forms.CheckboxSelectMultiple()
        }


class ReviewForm(forms.ModelForm): 
    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user')
        super().__init__(*args, **kwargs)
        
    def save(self, game):
        review = Review.objects.create(
            text=self.cleaned_data['text'],
            rating=self.cleaned_data['rating'],
            author=self.user,
            game=game
        )
        return review
    class Meta:
        model = Review
        fields = ['text', 'rating']