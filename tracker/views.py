from django.shortcuts import render
from django.utils import timezone
from .forms import FoodEntryForm
from .models import FoodEntry

# Create your views here.

def home(request):
    today = timezone.localdate()

    if request.method == 'POST':
        form = FoodEntryForm(request.POST)

        if form.is_valid():
            form.save()
            form = FoodEntryForm()
    else:
        form = FoodEntryForm()

    food_entries = FoodEntry.objects.filter(date_added=today).order_by('-id')

    total_calories = sum(entry.calories for entry in food_entries)

    context = {
        'form': form,
        'food_entries': food_entries,
        'total_calories': total_calories,
    }

    return render(request, 'tracker/home.html', context)

