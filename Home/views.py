from django.shortcuts import render,HttpResponse
from .models import Prodact,Prodact_categories
# Create your views here.
def home(request):
    prodact_item_object_erkek=Prodact.objects.filter(prodact_categories=1)
    prodact_item_object_kadın=Prodact.objects.filter(prodact_categories=2)
    prodact_item_object_cocuk=Prodact.objects.filter(prodact_categories=3)
    return render(request,'Home/home.html',{'erkek':prodact_item_object_erkek,
                                            'kadın':prodact_item_object_kadın,
                                            'cocuk':prodact_item_object_cocuk})

def popiler_detay(request,slug):
    isim=Prodact.objects.filter(prodact_name=slug)
    return render(request,'Home/single-product.html',{'value':isim,
                                                      })
    