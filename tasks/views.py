# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.http import JsonResponse
from .models import Task
from .forms import TaskForm, CustomUserCreationForm
from django.views.generic import ListView

def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to TaskFlow.')
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'tasks/register.html', {'form': form})

@login_required
def dashboard(request):
    return render(request, 'tasks/dashboard.html')


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/jobs/task_form.html', {'form': form})


@login_required
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    
    messages.success(request, f'Task marked as {"completed" if task.completed else "pending"}')
    return redirect('dashboard')

@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk,user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.post, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/jobs/task_update.html', {'form': form, 'task': task})



@login_required
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return redirect('task_detail', pk=task.pk)              


class TaskListView(ListView):
    model = Task
    template_name = 'tasks/jobs/task_list.html'
    context_object_name = 'tasks'
    
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by('-created_at')
    
@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, 'tasks/jobs/task_detail.html', {'task': task})