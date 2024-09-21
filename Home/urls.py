from django.urls import path
from . import views
from .forms import loginform, PasswordResetForm, PasswordChangeForm,MyPasswordResetForm
from django.contrib.auth import views as auth_view

urlpatterns = [
    path('home/', views.home, name='home'),
    path('', views.home),
    path('home/popiler/<str:slug>/', views.popiler_detay, name='erkek_popiler'),
    path('register/', views.CustomerRegisterView.as_view(), name='register'),
    path('accounts/login/', auth_view.LoginView.as_view(template_name='Home/login.html', authentication_form=loginform), name='login'),
    path('profile/', views.ProfileView.as_view(), name='Profile'),
    path('addres/', views.AddressView.as_view(), name='adres'),
    path('addres/update/<int:pk>/', views.UpdateAddressView.as_view(), name='adres_update'),

    path('password-reset/', auth_view.PasswordResetView.as_view(template_name='Home/pasword_reset.html', form_class=PasswordResetForm), name='password_reset'),

    path('passwordchange/', auth_view.PasswordChangeView.as_view(template_name='Home/changespassword.html', form_class=PasswordChangeForm, success_url='/passwordchangedone/'), name='passwordchange'),

    path('passwordchangedone/', auth_view.PasswordChangeDoneView.as_view(template_name='Home/passwordchangedone.html'), name='passwordchangedone'),

    path('logout/', auth_view.LogoutView.as_view(next_page='login'), name='logout'),
    # path('password-reset/',auth_view.PasswordResetView.as_view(template_name='Home/pasword_reset.html',form_class=MyPasswordResetForm))
]
