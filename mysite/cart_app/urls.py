from .views import *
from rest_framework import  routers
from  django.urls import path, include

router = routers.DefaultRouter()
router.register(r'cart', CartViewSet, basename='cart')
router.register(r'cart_items', CartItemViewSet, basename='cart_items')


urlpatterns = [
    path('', include(router.urls)),
    ]