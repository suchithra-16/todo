
from django.http import HttpResponse
from django.shortcuts import render

from todo.models import Todo

def home(request):
    tasks=Todo.objects.filter(is_completed=False)
    print(tasks)
    context={
        'tasks':tasks,
    }
    return render(request,'home-todo.html',context)