from django.urls import path
from .views import ProvidersView, OrdersView

urlpatterns = [
    path('sap/providers/', ProvidersView.as_view(), name='sap_providers'),
    path('orders/', OrdersView.as_view(), name='orders')
]