from django.urls import path
from .views import ProvidersView, OrdersView

urlpatterns = [
    path('sap/providers/', ProvidersView.as_view(), name='sap_providers'),
    path('', OrdersView.as_view(), name='orders')
]