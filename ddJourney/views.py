from django.shortcuts import render
from .models import LearningJourney  # import your model

def index(request):
    # Get all Learning Journey entries from the database
    journeys = LearningJourney.objects.all()
    
    # Pass them to the template
    return render(request, 'ddJourney/index.html', {'journeys': journeys})

def aboutMe(request):
    return render(request, 'ddJourney/aboutMe.html')
