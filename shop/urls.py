from django.contrib import admin
from django.urls import path
from .views import index,contact,tracking,search,productview,checkout,productlist

urlpatterns = [
    path('',index,name='shop'),
    path('about/',index,name='aboutUs'),
    path('contact/',contact,name='contactUs'),
    path('tracking/',tracking,name='tracking'),
    path('search/',search,name='search'),
    path('productview/',productview,name='productview'),
    path('checkout/',checkout,name='checkout'),
    path('product/',productlist, name='ProductItems'),
]


