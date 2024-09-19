from django.shortcuts import render, get_object_or_404
from .models import Prodact, Customer
from .forms import CustomerRegistrationForm, loginform, CustomerProfileForm
from django.views import View
from django.contrib import messages

def home(request):
    prodact_item_object_erkek = Prodact.objects.filter(prodact_categories=1)
    prodact_item_object_kadın = Prodact.objects.filter(prodact_categories=2)
    prodact_item_object_cocuk = Prodact.objects.filter(prodact_categories=3)
    return render(request, 'Home/home.html', {
        'erkek': prodact_item_object_erkek,
        'kadın': prodact_item_object_kadın,
        'cocuk': prodact_item_object_cocuk,
    })

def popiler_detay(request, slug):
    isim = get_object_or_404(Prodact, slug=slug)  # 'slug' benzersiz olmalı
    return render(request, 'Home/single-product.html', {'value': isim})

class CustomerRegisterView(View):
    def get(self, request):
        form = CustomerRegistrationForm()
        return render(request, 'Home/girişForm.html', {'form': form})

    def post(self, request):
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Başarılı bir şekilde kayıt yapıldı...')
        else:
            messages.error(request, 'Hata meydana geldi, lütfen tekrar deneyin.')
        return render(request, 'Home/girişForm.html', {'form': form})

class ProfileView(View):
    def get(self, request):
        form = CustomerProfileForm()
        return render(request, 'Home/profile.html', {'form': form})

    def post(self, request):
        form = CustomerProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, 'Profil güncellendi.')
        else:
            messages.error(request, 'Bir hata meydana geldi. Lütfen tekrar deneyin.')
        return render(request, 'Home/profile.html', {'form': form})

class AddressView(View):
    def get(self, request):
        add = Customer.objects.filter(user=request.user)
        return render(request, 'Home/addres.html', {'naber': add})

class UpdateAddressView(View):
    def get(self, request, pk):
        add = get_object_or_404(Customer, pk=pk)
        form = CustomerProfileForm(instance=add)
        return render(request, 'Home/adres_update.html', {'form': form})

    def post(self, request, pk):
        add = get_object_or_404(Customer, pk=pk)
        form = CustomerProfileForm(request.POST, instance=add)
        if form.is_valid():
            form.save()
            messages.success(request, 'Adres güncellendi.')
        else:
            messages.error(request, 'Bir hata meydana geldi. Lütfen tekrar deneyin.')
        return render(request, 'Home/adres_update.html', {'form': form})
