import os
import json
import logging
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.conf import settings
from .serializers import OrderSerializer

logger = logging.getLogger(__name__)

class ProvidersView(APIView):
    """
    API view to fetch providers of sap service.
    """
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            file_path = os.path.join(settings.BASE_DIR, 'data', 'sap_providers.json')

            with open(file_path, 'r', encoding='utf-8') as file:
                providers = json.load(file)

            logger.info(f"Successfully fetched {len(providers)} providers from SAP mock.")
            return Response(providers, status=status.HTTP_200_OK)
        
        except FileNotFoundError:
            logger.error("SAP providers not found.")
            return Response({"error": "SAP providers not found."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
        except json.JSONDecodeError:
            logger.error("Invalid JSON format in SAP providers.")
            return Response({"error": "Invalid JSON format in SAP providers."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        except Exception as e:
            logger.exception(f"Unexpected error fetching SAP providers: {str(e)}")
            return Response({"error": "Unexpected error fetching SAP providers."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class OrdersView(APIView):
    """
    API view to create purchase orders.
    """
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = OrderSerializer(data=request.data)
        if serializer.is_valid():
            order = serializer.save()
            logger.info(f"Order {order.id} created")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        logger.error(f"Order creation failed: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)