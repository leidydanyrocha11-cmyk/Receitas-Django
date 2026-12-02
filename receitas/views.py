from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .forms import ReceitaForm
from .models import Receita


def home(request):
    # Estado na SESSÃO: quantas vezes este visitante abriu o livro de receitas
    entradas = request.session.get('entradas', 0) + 1
    request.session['entradas'] = entradas

    # Estado no BANCO DE DADOS: todas as receitas
    receitas = Receita.objects.all()
    return render(request, 'receitas/home.html', {
        'receitas': receitas,
        'entradas': entradas,
    })


def detalhe(request, receita_id):
    receita = get_object_or_404(Receita, id=receita_id)
    return render(request, 'receitas/detalhe.html', {'receita': receita})


@require_POST
def fiz_receita(request, receita_id):
    receita = get_object_or_404(Receita, id=receita_id)
    receita.vezes_feita += 1
    receita.save()
    return redirect('detalhe', receita_id=receita.id)


def cadastrar(request):
    if request.method == 'POST':
        form = ReceitaForm(request.POST)
        if form.is_valid():
            receita = form.save()
            return redirect('detalhe', receita_id=receita.id)
    else:
        form = ReceitaForm()

    return render(request, 'receitas/cadastrar.html', {'form': form})
