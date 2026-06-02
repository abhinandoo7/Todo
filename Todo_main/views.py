from django.http import HttpResponse
from django.shortcuts import render
from todo.models import Task

def home(request):
    taskss = Task.objects.filter(is_complected=False).order_by('-updated_at')
    context = {
        'homeies':home,
        'task123':taskss,
    }
    return render(request,'home.html', context)