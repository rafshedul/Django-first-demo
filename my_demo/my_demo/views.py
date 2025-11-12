from django.shortcuts import render,redirect
from django.http import HttpResponse
from . import models

def home(request):
    # my_product = models.Product
    # product_list = [
    #     my_product(name='Lungi', price=50, description='Nothing', stock=100, category='Cloth'),
    #     my_product(name='Shorts', price=100, description='Nothing', stock=110, category='Dress'),
    #     my_product(name='Socks', price=30, description='Nothing', stock=100, category='Accessories'),
    #     my_product(name='Jersey', price=200, description='Good', stock=70, category='Sports'),
    # ]
    # all_products = models.Product.objects.all() 
    return render(request, 'customer.html')

def about(request):
    
    all_products = models.Product.objects.all()
    my_data={'product':all_products}
    return render(request,'index.html',my_data)

 
def customer(request):
     name=request.POST.get('name')
     price=request.POST.get('price')
     description=request.POST.get('description')
     stock=request.POST.get('stock')
     category=request.POST.get('category')
     my_product=models.Product(name=name,price=price,description=description,stock=stock,category=category)
     my_product.save()

     return redirect('insert_about')