from django.shortcuts import render
from .serializers import *
from rest_framework import  viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated




class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Фильтруем строго по ID (числу/строке), а не по объекту целиком
        return Cart.objects.filter(user=self.request.user.id)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user.id)






class CartItemViewSet(viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer
    permission_classes = [IsAuthenticated]


