from django.urls import path
from products import views
urlpatterns = [
    path('showproducts',views.show_product),
    path('cart', views.show_cart)
]
