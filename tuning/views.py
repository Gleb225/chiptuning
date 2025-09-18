from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import CarModel, ChipTune

def home(request):
    return render(request, 'tuning/home.html')

def cars(request):
    cars_list = CarModel.objects.all()
    return render(request, 'tuning/cars.html', {'cars': cars_list})

def chiptunes(request):
    tunes = ChipTune.objects.all()
    return render(request, 'tuning/chiptunes.html', {'tunes': tunes})

