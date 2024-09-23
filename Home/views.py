from django.shortcuts import render, get_object_or_404,redirect # type: ignore
from .models import Prodact, Customer,Cart
from .forms import CustomerRegistrationForm, loginform, CustomerProfileForm
from django.views import View # type: ignore
from django.contrib import messages # type: ignore
from django.contrib.auth.decorators import login_required # type: ignore
from django.utils.decorators import method_decorator # type: ignore

def home(request):
    prodact_item_object_erkek = Prodact.objects.all()
    return render(request, 'Home/home.html', {
        'erkek': prodact_item_object_erkek,
    })

def popiler_detay(request, slug):
    isim = get_object_or_404(Prodact, slug=slug)
    return render(request, 'Home/single-product.html',{'isim': isim})

class CustomerRegisterView(View):
    #Kullanıcının siteye girdiği zaman formu görmesini sağlayan fonksiyon.
    def get(self, request):
        form = CustomerRegistrationForm()
        return render(request, 'Home/register.html', {'form': form})
    
    #Sitede kullanıcının formu veritabanına göndermesini sağlayan fonksiyon bu şekilde
    def post(self, request):
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Başarılı bir şekilde kayıt yapıldı...')
        else:
            messages.error(request, 'Hata meydana geldi, lütfen tekrar deneyin.')
        return render(request, 'Home/register.html', {'form': form})
    

#Giriş yapmadan gözükmesini istemedeiğim için bu fonksiyon gerekli.
@method_decorator(login_required, name='dispatch')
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

@method_decorator(login_required, name='dispatch')
class AddressView(View):
    def get(self, request):
        add = Customer.objects.filter(user=request.user)
        return render(request, 'Home/addres.html', {'naber': add})

@method_decorator(login_required, name='dispatch')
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


def add_to_card(request):
    user=request.user
    prodact_id=request.GET.get('prod_id')
    prodact=Prodact.objects.get(pk=prodact_id)
    Cart(user=user,Prodact=prodact).save()
    return redirect('/cart')

def show_card(request):
    user = request.user
    cart = Cart.objects.filter(user=user)
    amount = 0
    for p in cart:
        value = p.quantity * p.Prodact.price
        amount += value

    totalAmount = amount
    return render(request, 'Home/addtocart.html', locals())
