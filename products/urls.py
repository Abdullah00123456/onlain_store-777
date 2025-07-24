from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('man/', views.man_products, name='man'),
    path('woman/', views.woman_products, name='woman'),
    path('contacts/', views.contacts, name='contacts'),
]
