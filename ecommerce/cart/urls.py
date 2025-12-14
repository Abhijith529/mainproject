from django.contrib import admin
from django.urls import path

from cart import views

app_name="cart"
urlpatterns = [
    path('AddToCart/<int:i>',views.Addcart.as_view(),name="addtocart"),
    path('Decrement/<int:i>',views.Cartdecrement.as_view(),name="decrement"),
    path('remove/<int:i>',views.Remove.as_view(),name="remove"),
    path('cart',views.CartView.as_view(),name="cart"),
    path('checkout',views.Checkout.as_view(),name="checkout"),
    path('payment_success',views.Payment_success.as_view(),name="payment_success"),
    path('Your_Orders',views.Your_order.as_view(),name="yourorder"),


]