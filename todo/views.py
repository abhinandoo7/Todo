from django.shortcuts import render , redirect
from django.http import HttpResponse
from todo.models import Task
# Create your views here.
def addtask(request):
    task = request.POST['task']
    Task.objects.create(tasks=task)
    return redirect('home')

 