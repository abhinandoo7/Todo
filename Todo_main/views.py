from django.http import HttpResponse
from django.shortcuts import render
from todo.models import Task

def home(request):
    taskss = Task.objects.filter(is_complected=False).order_by('-updated_at')
    completed_task = Task.objects.filter(is_complected=True).order_by('-updated_at')
    print(completed_task)
    context = {
        'homeies':home,
        'task123':taskss,
        'completed_task':completed_task,
    }
    return render(request,'home.html', context)