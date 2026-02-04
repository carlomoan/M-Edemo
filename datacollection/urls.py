from django.urls import path
from . import views

app_name = 'datacollection'

urlpatterns = [
    path('forms/', views.form_list, name='form_list'),
    path('forms/create/', views.form_create, name='form_create'),
    path('forms/<int:pk>/', views.form_detail, name='form_detail'),
    path('forms/<int:pk>/update/', views.form_update, name='form_update'),
    path('forms/<int:pk>/render/', views.form_render, name='form_render'),
    path('indicators/', views.indicator_data_list, name='indicator_data_list'),
    path('indicators/submit/', views.indicator_data_create, name='indicator_data_create'),
    path('indicators/<int:pk>/', views.indicator_data_detail, name='indicator_data_detail'),
    path('indicators/<int:pk>/update/', views.indicator_data_update, name='indicator_data_update'),
    path('activity-reports/', views.activity_report_list, name='activity_report_list'),
    path('activity-reports/submit/', views.activity_report_create, name='activity_report_create'),
    path('activity-reports/<int:pk>/', views.activity_report_detail, name='activity_report_detail'),
    path('activity-reports/<int:pk>/update/', views.activity_report_update, name='activity_report_update'),
    path('activity-reports/<int:pk>/approve/', views.activity_report_approve, name='activity_report_approve'),
    path('reviews/', views.review_list, name='review_list'),
    path('approve/<int:pk>/', views.approve_submission, name='approve_submission'),
    path('reject/<int:pk>/', views.reject_submission, name='reject_submission'),
    path('export/indicators/', views.export_indicator_data_excel, name='export_indicator_data_excel'),
    path('import/indicators/', views.import_indicators, name='import_indicators'),
    path('imports/', views.import_log_list, name='import_log_list'),
    path('imports/<int:pk>/', views.import_log_detail, name='import_log_detail'),
]
