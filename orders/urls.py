from django.urls import path
from .views import ProvidersView

urlpatterns = [
    path('sap/providers/', ProvidersView.as_view(), name='sap_providers'),
]