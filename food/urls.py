from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('order/<int:item_id>/', views.order_confirm, name='order_confirm'),
    path('order/success/', views.order_success, name='order_success'),
]
