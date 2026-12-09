
from django.shortcuts import render
from django.utils import timezone

from .forms import FoodEntryForm
from .models import FoodEntry


def home(request):
    today = timezone.localdate()

    if request.method == 'POST':
        action = request.POST.get('action')

      
        if action == 'add':
            form = FoodEntryForm(request.POST)

            if form.is_valid():
                form.save()
                form = FoodEntryForm()

       
        elif action == 'delete':
            entry_id = request.POST.get('entry_id')

            if entry_id and entry_id.isdigit():
                FoodEntry.objects.filter(
                    id=entry_id,
                    date_added=today
                ).delete()

            form = FoodEntryForm()

        # Reset all food entries for today
        elif action == 'reset':
            FoodEntry.objects.filter(
                date_added=today
            ).delete()

            form = FoodEntryForm()

        else:
            form = FoodEntryForm()

    else:
        form = FoodEntryForm()

  
    food_entries = FoodEntry.objects.filter(
        date_added=today
    ).order_by('-id')

    # Calculate today's total calories
    total_calories = sum(
        entry.calories for entry in food_entries
    )

    context = {
        'form': form,
        'food_entries': food_entries,
        'total_calories': total_calories,
    }

    return render(request, 'tracker/home.html', context)
