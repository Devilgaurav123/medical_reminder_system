from rest_framework.routers import DefaultRouter
from .views import MedicineViewSet, SaleViewSet

router = DefaultRouter()
router.register(r'medicines', MedicineViewSet)
router.register(r'sales', SaleViewSet)

urlpatterns = router.urls
