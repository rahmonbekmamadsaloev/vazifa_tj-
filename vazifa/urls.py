from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path ('create_resume/',ResumeView.as_view()),
    path('get_resume/<int:pk>/', PutView.as_view()),
    path('patch<int:pk>/', PatchView.as_view()),
]
