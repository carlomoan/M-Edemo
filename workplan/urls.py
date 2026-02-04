from django.urls import path
from . import views

app_name = 'workplan'

urlpatterns = [
    # Fiscal Years
    path('fiscal-years/', views.fiscal_year_list, name='fiscal_year_list'),
    path('fiscal-years/create/', views.fiscal_year_create, name='fiscal_year_create'),
    path('fiscal-years/<int:pk>/', views.fiscal_year_detail, name='fiscal_year_detail'),
    path('fiscal-years/<int:pk>/update/', views.fiscal_year_update, name='fiscal_year_update'),
    
    # Results Framework
    path('results-framework/', views.results_framework_list, name='results_framework_list'),
    path('results-framework/create/', views.results_framework_create, name='results_framework_create'),
    path('results-framework/<int:pk>/', views.results_framework_detail, name='results_framework_detail'),
    path('results-framework/<int:pk>/update/', views.results_framework_update, name='results_framework_update'),
    
    # Indicators
    path('indicators/', views.indicator_list, name='indicator_list'),
    path('indicators/create/', views.indicator_create, name='indicator_create'),
    path('indicators/<int:pk>/', views.indicator_detail, name='indicator_detail'),
    path('indicators/<int:pk>/update/', views.indicator_update, name='indicator_update'),
    
    # Activities
    path('activities/', views.activity_list, name='activity_list'),
    path('activities/create/', views.activity_create, name='activity_create'),
    path('activities/<int:pk>/', views.activity_detail, name='activity_detail'),
    path('activities/<int:pk>/update/', views.activity_update, name='activity_update'),
    
    # Workplans
    path('workplans/', views.workplan_list, name='workplan_list'),
    path('workplans/create/', views.workplan_create, name='workplan_create'),
    path('workplans/<int:pk>/', views.workplan_detail, name='workplan_detail'),
    path('workplans/<int:pk>/update/', views.workplan_update, name='workplan_update'),
    path('workplans/<int:pk>/submit/', views.workplan_submit, name='workplan_submit'),
    path('workplans/<int:pk>/review/', views.workplan_review, name='workplan_review'),
]
