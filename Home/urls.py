from django.urls import path
from . import views
from .forms import loginform
from django.contrib.auth import views as auth_view

urlpatterns = [
    path('home/', views.home, name='home'),
    path('', views.home),
    path('home/popiler/<str:slug>/', views.popiler_detay, name='erkek_popiler'),
    path('register/', views.CustomerRegisterView.as_view(), name='register'),
    path('accounts/login/', auth_view.LoginView.as_view(template_name='Home/login.html', authentication_form=loginform), name='login'),
    path('profile/', views.ProfileView.as_view(), name='Profile'),
    path('addres/', views.AddressView, name='adres')  # 'AddressView' sınıfını kullanarak view tanımlıyoruz
]
