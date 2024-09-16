from django.contrib import admin
from django.urls import path,include
from .views import home,popiler_detay
urlpatterns = [
    path('home',home),
    path('',home),
    path('home/popiler/<str:slug>',popiler_detay,name='erkek_popiler')
]