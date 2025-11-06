from rest_framework import viewsets
from .models import produto
from .serializer import produtosSerializer

class produtoViewSet(viewsets.ModelViewSet):

    serializer_class =produtosSerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        return produto.objects.filter(owner=self.request.user)