from django import forms
from .models import Receita


class ReceitaForm(forms.ModelForm):
    class Meta:
        model = Receita
        fields = ['nome', 'tipo', 'tempo_preparo', 'porcoes', 'ingredientes', 'modo_preparo']
        labels = {
            'nome': 'Nome da receita',
            'tipo': 'Tipo',
            'tempo_preparo': 'Tempo de preparo (em minutos)',
            'porcoes': 'Porções (de 1 a 20)',
            'ingredientes': 'Ingredientes (um por linha)',
            'modo_preparo': 'Modo de preparo',
        }

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        if len(nome) < 2:
            raise forms.ValidationError('O nome precisa ter pelo menos 2 letras.')
        if Receita.objects.filter(nome__iexact=nome).exists():
            raise forms.ValidationError('Essa receita já está no livro!')
        return nome

    def clean_porcoes(self):
        porcoes = self.cleaned_data['porcoes']
        if porcoes < 1:
            raise forms.ValidationError('A receita precisa render pelo menos 1 porção.')
        if porcoes > 20:
            raise forms.ValidationError('O máximo é 20 porções.')
        return porcoes
