from django.db import models # type: ignore
from ckeditor.fields import RichTextField # type: ignore
from django.utils.text import slugify # type: ignore
from django.contrib.auth.models import User # type: ignore

class Prodact_categories(models.Model):  
    categori_name = models.CharField(max_length=12)
    slug = models.SlugField(unique=True, blank=True, null=False, db_index=True)
    isActive = models.BooleanField()
    def __str__(self) -> str:
        return self.categori_name

class Prodact(models.Model):
    prodact_name = models.CharField(max_length=25)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    technical_specifications = models.TextField(max_length=150)
    images = models.ImageField()
    isActive = models.BooleanField()
    date = models.DateField(auto_now=True)
    slug = models.SlugField(unique=True, blank=True, null=False, db_index=True)
    prodact_categories = models.ForeignKey(Prodact_categories, on_delete=models.CASCADE)

STATE_CHOICES=(('İstanbul','İstanbul'),
               ('İzmir','izmir'),
               ('Çorum','Çorum'))


class Customer(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=200)
    locality=models.CharField(max_length=200)
    city=models.CharField(max_length=50)
    mobile=models.IntegerField()
    zipcode=models.IntegerField()
    state=models.CharField(choices=STATE_CHOICES,max_length=100)

class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    Prodact=models.ForeignKey(Prodact,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
    date=models.DateField(auto_now=True)
    @property
    def total(self):
        return self.quantity * self.Prodact.price