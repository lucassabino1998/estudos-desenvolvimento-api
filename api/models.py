from django.db import models
from django.contrib.auth.models import User

class produto(models.Model):
    Descrição = models.CharField(max_length=15)
    Quantidade = models.IntegerField()
    Valor = models.DecimalField(max_digits=10, decimal_places=2)

    owner = models.ForeignKey(User, related_name='produto', on_delete=models.CASCADE, null=True, blank=True)

    class Meta:
        verbose_name = 'produto'
        verbose_name_plural ='produtos'

    def __str__(self):
        return f'produto:  {self.Descrição}    Quantidade   {self.Quantidade}     Valor  {self.Valor}'
    
