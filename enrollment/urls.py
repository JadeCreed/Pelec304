from django.urls import path
from . import views

urlpatterns = [
    path('student/', views.student_form_view, name='student_form'),
    path('parent/', views.parent_form_view, name='parent_form'),
    path('subject/', views.subject_form_view, name='subject_form'),
    path('school/', views.school_form_view, name='school_form'),
    path('dashboard/', views.dashboard_view, name='dashboard'),

]
    
