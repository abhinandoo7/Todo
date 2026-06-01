from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    context = {
        'homeies':home
    }
    return render(request,'home.html', context)