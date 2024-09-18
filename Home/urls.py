from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home),  # No .as_view() for function-based view
    path('', views.home),  # No .as_view() for function-based view
    path('home/popiler/<str:slug>', views.popiler_detay, name='erkek_popiler'),  # No .as_view() for FBV
    path('register/', views.costemerRegisterView.as_view(),name='login')  # Keep as_view() for class-based view
]
