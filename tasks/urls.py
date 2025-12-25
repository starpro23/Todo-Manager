from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views
from .views import TaskListView, task_create, task_detail, task_update, delete_task
from tasks.views import dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'),
    path('tasks/', TaskListView.as_view(), name='task_list'),
    path('tasks/create/', task_create, name='task_create'),

    path('register/', 
         views.register, 
         name='register'),

    path('login/',
          auth_views.LoginView.as_view(template_name='tasks/login.html'), 
          name='login'),

    # Logout should use Django's built-in view
    path('accounts/logout/', 
         auth_views.LogoutView.as_view(template_name='tasks/logged_out.html'), 
         name='logout'),

    path('task/<int:task_id>/toggle/',
          views.toggle_task, 
          name='toggle_task'),

    path('task/<int:pk>/edit/', task_update, name='task_update'),

    path('task/<int:task_id>/delete/',
          views.delete_task, 
          name='delete_task'),

    path('tasks/', TaskListView.as_view(), name='task_list'),

    path('tasks/<int:pk>/', task_detail, name='task_detail')
]