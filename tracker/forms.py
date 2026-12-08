
from django import forms
from .models import FoodEntry


class FoodEntryForm(forms.ModelForm):

    class Meta:
        model = FoodEntry
        fields = ['food_name', 'calories']

        widgets = {
            'food_name': forms.TextInput(attrs={
                'placeholder': 'Enter food name'
            }),

            'calories': forms.NumberInput(attrs={
                'placeholder': 'Enter calories',
                'min': '1'
            }),
        }
