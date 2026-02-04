from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('templates/', views.report_template_list, name='report_template_list'),
    path('templates/create/', views.report_template_create, name='report_template_create'),
    path('templates/<int:pk>/', views.report_template_detail, name='report_template_detail'),
    path('templates/<int:pk>/update/', views.report_template_update, name='report_template_update'),
    path('generated/', views.generated_report_list, name='generated_report_list'),
    path('generated/create/', views.generated_report_create, name='generated_report_create'),
    path('generated/<int:pk>/', views.generated_report_detail, name='generated_report_detail'),
    path('dashboards/', views.dashboard_list, name='dashboard_list'),
    path('dashboards/create/', views.dashboard_create, name='dashboard_create'),
    path('dashboards/<int:pk>/', views.dashboard_render, name='dashboard_render'),
    path('dashboards/<int:pk>/update/', views.dashboard_update, name='dashboard_update'),
]
