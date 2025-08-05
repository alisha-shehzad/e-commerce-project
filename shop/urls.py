from django.urls import path
from . import views
from .views import (
    ProductListCreateAPIView,
    ProductRetrieveUpdateDestroyAPIView,
    RegisterView,
    place_order,
    order_history
)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # Template Views (optional)
    path('', views.product_list, name='product_list'),
    path('signup/', views.signup, name='signup'),

    # Product API
    path('products/', ProductListCreateAPIView.as_view(), name='product-list-create'),
    path('products/<int:pk>/', ProductRetrieveUpdateDestroyAPIView.as_view(), name='product-detail'),

    # Auth API
    path('api/signup/', RegisterView.as_view(), name='signup'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Checkout & History
    path('api/checkout/', place_order, name='place-order'),
    path('api/history/', order_history, name='order-history'),
]
