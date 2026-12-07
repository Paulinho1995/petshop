from rest_framework.routers import SimpleRouter
from .views import AgendamentoViewSet

router = SimpleRouter()
router.register('agendamentos', AgendamentoViewSet, basename='agendamento')

urlpatterns = router.urls