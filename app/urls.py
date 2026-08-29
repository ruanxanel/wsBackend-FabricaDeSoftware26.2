from rest_framework import routers
from .views import AutorViewSet, LivroViewSet

router = routers.DefaultRouter()
router.register(r'autores', AutorViewSet)
router.register(r'livros', LivroViewSet)

urlpatterns = router.urls