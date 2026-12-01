
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task


def home(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')

        if title:
            Task.objects.create(
                title=title,
                description=description
            )

        return redirect('home')

    tasks = Task.objects.all().order_by('-created_at')

    return render(request, 'todo/home.html', {
        'tasks': tasks
    })


def update_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.save()

        return redirect('home')

    return render(request, 'todo/update.html', {
        'task': task
    })


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.delete()

    return redirect('home')


def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.completed = not task.completed
        task.save()

    return redirect('home')
