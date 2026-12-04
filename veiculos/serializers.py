import re
from rest_framework import serializers
from .models import Veiculo

class VeiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Veiculo
        fields = [
            'id',
            'placa',
            'modelo',
            'cor',
            'tipo',
            'hora_entrada',
            'hora_saida',
            'valor_pago',
        ]
        read_only_fields = ['id', 'hora_entrada', 'hora_saida', 'valor_pago']

    def validate_placa(self, value):
        placa_formatada = value.strip().upper()
        padrao_mercosul = r'^[A-Z]{3}[0-9][A-Z][0-9]{2}$'
        padrao_antigo = r'^[A-Z]{3}-[0-9]{4}$'

        if not (re.match(padrao_mercosul, placa_formatada) or re.match(padrao_antigo, placa_formatada)):
            raise serializers.ValidationError(
                "Formato de placa invalido. Use o padrao Mercosul (ABC1D23) ou antigo (ABC-1234)."
            )
        return placa_formatada

    def validate(self, data):
        placa = data.get('placa')
        if placa:
            qs = Veiculo.objects.filter(placa=placa, hora_saida__isnull=True)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)
            
            if qs.exists():
                raise serializers.ValidationError({
                    "placa": "Este veiculo ja se encontra no patio e ainda nao registrou saida."
                })
        return data
