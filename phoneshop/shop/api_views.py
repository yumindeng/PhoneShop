from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Pokupatel, Tovar, Zakaz, ZakazItem
from .serializers import (
    PokupatelSerializer, TovarSerializer, 
    ZakazSerializer, ZakazCreateSerializer, ZakazItemSerializer
)


class IsAdminOrReadOnly(permissions.BasePermission):
    """Allow read-only access for all, write access for admin/staff only"""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff


class PokupatelViewSet(viewsets.ModelViewSet):
    queryset = Pokupatel.objects.all()
    serializer_class = PokupatelSerializer
    permission_classes = [permissions.IsAuthenticated]


class TovarViewSet(viewsets.ModelViewSet):
    queryset = Tovar.objects.all()
    serializer_class = TovarSerializer
    permission_classes = [IsAdminOrReadOnly]

    @action(detail=False, methods=['get'])
    def in_stock(self, request):
        """Get products that are in stock"""
        products = Tovar.objects.filter(stock__gt=0)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)


class ZakazViewSet(viewsets.ModelViewSet):
    queryset = Zakaz.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ZakazCreateSerializer
        return ZakazSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Zakaz.objects.all()
        # Regular users can only see their own orders
        try:
            customer = Pokupatel.objects.get(user=user)
            return Zakaz.objects.filter(customer=customer)
        except Pokupatel.DoesNotExist:
            return Zakaz.objects.none()


class ZakazItemViewSet(viewsets.ModelViewSet):
    queryset = ZakazItem.objects.all()
    serializer_class = ZakazItemSerializer
    permission_classes = [permissions.IsAuthenticated]





