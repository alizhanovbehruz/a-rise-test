from django.urls import path
from .views import BomListView, bom_create_view, bom_update_view

urlpatterns = [
    path('', BomListView.as_view(), name='bom-list'),
    path('create/', bom_create_view, name='bom-create'),
    path('<int:pk>/update/', bom_update_view, name='bom-update'),
]