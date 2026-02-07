from django.urls import path
from . import views

app_name = 'projects'

urlpatterns = [
    # Programs
    path('programs/', views.program_list, name='program_list'),
    path('programs/create/', views.program_create, name='program_create'),
    path('programs/<int:pk>/update/', views.program_update, name='program_update'),

    # Projects
    path('', views.project_list, name='project_list'),
    path('<int:pk>/', views.project_detail, name='project_detail'),
    path('create/', views.project_create, name='project_create'),
    path('<int:pk>/update/', views.project_update, name='project_update'),

    # Stakeholders
    path('stakeholders/', views.stakeholder_list, name='stakeholder_list'),
    path('stakeholders/create/', views.stakeholder_create, name='stakeholder_create'),
    path('stakeholders/<int:pk>/update/', views.stakeholder_update, name='stakeholder_update'),
]
