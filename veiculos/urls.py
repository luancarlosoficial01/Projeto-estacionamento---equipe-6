from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VeiculoViewSet, resumo_estacionamento

router = DefaultRouter()
router.register(r'veiculos', VeiculoViewSet, basename='veiculo')

urlpatterns = [
    path('veiculos/resumo/', resumo_estacionamento, name='veiculos-resumo'),
    path('', include(router.urls)),
]