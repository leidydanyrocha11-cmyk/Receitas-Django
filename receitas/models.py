from django.db import models


class Receita(models.Model):
    TIPOS = [
        ('doce', '🍰 Doce'),
        ('salgado', '🥪 Salgado'),
        ('bebida', '🥤 Bebida'),
    ]

    nome = models.CharField(max_length=60)
    tipo = models.CharField(max_length=10, choices=TIPOS)
    tempo_preparo = models.PositiveIntegerField(default=30)   # em minutos
    porcoes = models.PositiveIntegerField(default=4)          # de 1 a 20
    ingredientes = models.TextField()                         # um por linha
    modo_preparo = models.TextField()
    vezes_feita = models.PositiveIntegerField(default=0)      # contador "Fiz esta receita"

    class Meta:
        verbose_name = 'receita'
        verbose_name_plural = 'receitas'

    def __str__(self):
        return self.nome
