from django.shortcuts import render
from .models import Prodact
from .forms import CustomerRegistrationForm
from django.views import View

# Function-based view for home
def home(request):
    prodact_item_object_erkek = Prodact.objects.filter(prodact_categories=1)
    prodact_item_object_kadın = Prodact.objects.filter(prodact_categories=2)
    prodact_item_object_cocuk = Prodact.objects.filter(prodact_categories=3)
    return render(request, 'Home/home.html', {
        'erkek': prodact_item_object_erkek,
        'kadın': prodact_item_object_kadın,
        'cocuk': prodact_item_object_cocuk,
    })

# Function-based view for popiler_detay
def popiler_detay(request, slug):
    isim = Prodact.objects.filter(prodact_name=slug)
    return render(request, 'Home/single-product.html', {'value': isim})

# Class-based view for customer registration
class costemerRegisterView(View):
    def get(self, request):
        form = CustomerRegistrationForm()
        return render(request, 'Home/girişForm.html', locals())
    def post(self,request):
        form=CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
        else:
            print('Hata verdi')
        
        return render(request, 'Home/girişForm.html', locals())
