from rest_framework import viewsets

from .models import Habilidad
from .serializers import HabilidadSerializer


class HabilidadViewSet(viewsets.ModelViewSet):

    queryset = Habilidad.objects.all()
    serializer_class = HabilidadSerializer
