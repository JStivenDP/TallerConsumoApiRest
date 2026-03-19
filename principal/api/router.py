from rest_framework.routers import DefaultRouter

from .views import HabilidadViewSet

router = DefaultRouter()
router.register(r'habilidades', HabilidadViewSet, basename='habilidad')

urlpatterns = router.urls
