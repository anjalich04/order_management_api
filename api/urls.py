from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView
from .views import RegisterView, ProductView, ProductDetailView  # ✅ ADD RegisterView
from .views import OrderView, OrderDetailView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', TokenObtainPairView.as_view()),

    path('products/', ProductView.as_view()),
    path('products/<int:pk>/', ProductDetailView.as_view()),
    path('orders/', OrderView.as_view()),
    path('orders/<int:pk>/', OrderDetailView.as_view()),
]