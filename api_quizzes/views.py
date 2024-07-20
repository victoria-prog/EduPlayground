from .serializers import SetSerializer
from rest_framework import viewsets
from .models import MySet

class MySetViewSet(viewsets.ModelViewSet):
    queryset = MySet.objects.all()
    serializer_class = SetSerializer
