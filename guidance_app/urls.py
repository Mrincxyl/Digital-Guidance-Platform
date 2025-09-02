from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('quiz/', views.quiz_view, name='quiz'),
    path('directory/', views.college_directory, name='directory'),
    path('timeline/', views.timeline, name='timeline'),
]