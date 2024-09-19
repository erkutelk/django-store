from django.shortcuts import render # type: ignore
from .models import Prodact,Customer
from .forms import CustomerRegistrationForm,loginform,CustomerProfileForm
from django.views import View # type: ignore
from django.contrib import messages # type: ignore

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
    isim = Prodact.objects.get(slug=slug)  # Ensure 'slug' is unique
    return render(request, 'Home/single-product.html', {'value': isim})

class CustomerRegisterView(View):
    def get(self, request):
        form = CustomerRegistrationForm()
        return render(request, 'Home/girişForm.html', {'form': form})

    def post(self, request):
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Başarılı bir şekilde giriş yapıldı...')
        else:
            messages.error(request,'Hata Meydana geldi lütfen tekrar deneyin')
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

def AddressView(request):
    add=Customer.objects.filter(user=request.user)
    return render(request,'Home/addres.html',{'naber':add})