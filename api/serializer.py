from rest_framework import serializers
from .models import produto

# api/serializers.py
class produtosSerializer(serializers.ModelSerializer):
    class Meta: 
        model = produto
        fields = ['id', 'Descrição', 'Quantidade', 'Valor', 'owner'] # <--- Corrigido
        read_only_fields = ['owner'] # <--- Corrigido