from django.db import models

class Veiculo(models.Model):
    TIPOS_DE_VEICULOS = [
        ('carro', 'Carro'),
        ('moto', 'Moto'),
        ('caminhonete', 'Caminhonete'),
    ]

    STATUS_DE_VEICULOS = [
        ('estacionado', 'Estacionado'),
        ('fora', 'Fora'),
    ]

    placa = models.CharField(max_Length=10)
    modelo = models.CharField(max_Length=150)
    cor = models.CharField(max_Length=50)
    tipo = models.CharField(max_Length=150, choices=TIPOS_DE_VEICULOS)
    status = models.CharField(max_Length=20, choices=STATUS_DE_VEICULOS, default='estacionado')
    hora_entrada = models.DateTimeField(auto_now_add=True)
    hora_saida = models.DateTimeField(null=True, blank=True)
    valor_pago = models.DecimalField( max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
        ordering = ['hora_entrada']

    def __str__(self):
        return f"{self.placa} - {self.modelo}"
    

