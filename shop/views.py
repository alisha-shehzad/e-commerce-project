from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .models import Product, CartItem, Order
from .serializers import ProductSerializer, RegisterSerializer, OrderSerializer


# -------------------- PRODUCT CRUD API --------------------
class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]


class ProductRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]


# -------------------- USER SIGNUP API --------------------
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer


# -------------------- CHECKOUT API (place order) --------------------
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def place_order(request):
    try:
        items = request.data.get('items')  # expecting list of items
        if not items:
            return Response({'error': 'No items provided'}, status=400)

        order = Order.objects.create(user=request.user)
        for item in items:
            product = Product.objects.get(id=item['product_id'])
            size = item.get('size', 'M')
            quantity = item.get('quantity', 1)

            CartItem.objects.create(
                user=request.user,
                product=product,
                size=size,
                quantity=quantity
            )

        order.items.set(CartItem.objects.filter(user=request.user))  # link cart items
        order.save()
        return Response({'message': 'Order placed successfully'})
    except Exception as e:
        return Response({'error': str(e)}, status=400)


# -------------------- ORDER HISTORY API --------------------
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


# -------------------- HTML TEMPLATE VIEWS (optional) --------------------
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
