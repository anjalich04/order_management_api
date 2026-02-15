from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import User, Product, Order
from .serializers import ProductSerializer, OrderSerializer


# 🔹 Product List + Create
class ProductView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]


# 🔹 Product Detail (GET, PUT, DELETE)
class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]


# 🔹 Register User
class RegisterView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        user = User.objects.create_user(
            username=username,
            password=password,
            role='CUSTOMER'
        )

        return Response(
            {"message": "User created successfully"},
            status=status.HTTP_201_CREATED
        )


# 🔹 Order List + Create
class OrderView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role == 'ADMIN':
            return Order.objects.all()

        return Order.objects.filter(user=user)


# 🔹 Order Detail
class OrderDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role == 'ADMIN':
            return Order.objects.all()

        return Order.objects.filter(user=user)