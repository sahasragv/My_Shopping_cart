from django.shortcuts import render
from django.http import HttpResponse
from .models import product
from math import ceil

# Create your views here.

def index(request):
    #products=product.objects.all()
    #print(products)
    
    #n=len(products)
    #nSlides=n//4+ceil((n/4)-(n//4))
    
    allprods=[]
    catprods= product.objects.values('category','id')
    cats={item['category'] for item in catprods}
    for cat in cats:
        prod=product.objects.filter(category=cat)
        n=len(prod)
        nSlides=n//4+ceil((n/4)-(n//4))
        allprods.append([prod, range(1,nSlides), nSlides])
        
    #params={'product':products, 'no_of_slides':nSlides, 'range':range(1,nSlides)}
    #allprods=[[products, range(1, len(products)), nSlides],[products, range(1, len(products)), nSlides]]
    params={'allprods':allprods}
    print(params)
    return render(request,'shop/index.html',params)

def about(request):
    return render(request,'shop/about.html')

def contact(request):
    return HttpResponse("we are at contact")

def tracking(request):
    return HttpResponse("we are at tracking")

def search(request):
    return HttpResponse("we are at search")

def productview(request):
    return HttpResponse("we are at productview")

def checkout(request):
    return HttpResponse("we are at checkout")

def productlist(request):
    context = {
        'product':product.objects.all()
    }
    return render(request,'shop/product.html',context)
