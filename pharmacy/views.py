from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny
from .models import Medicine, Sale
from .serializers import MedicineSerializer, SaleSerializer


class MedicineViewSet(ModelViewSet):
    queryset = Medicine.objects.all()
    serializer_class = MedicineSerializer
    permission_classes = [AllowAny]   # ✅ Anyone can access


class SaleViewSet(ModelViewSet):
    queryset = Sale.objects.all()
    serializer_class = SaleSerializer
    permission_classes = [AllowAny]   # ✅ Anyone can access
