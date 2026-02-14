from rest_framework.routers import DefaultRouter
from .views import IncidentViewSet

router = DefaultRouter()
# router.register(r"", IncidentViewSet)
router.register(r"", IncidentViewSet)


urlpatterns = router.urls
