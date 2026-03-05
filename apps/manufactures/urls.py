from django.urls import path
from .views import ManufacturingOrderListView, produce_view, order_create_view

urlpatterns = [
    path('', ManufacturingOrderListView.as_view(), name='order-list'),
    path('create/', order_create_view, name='order-create'),
    path('<int:pk>/produce/', produce_view, name='order-produce'),
]