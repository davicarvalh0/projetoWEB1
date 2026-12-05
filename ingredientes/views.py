from django.http import HttpResponse
from django.template import loader
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from .models import Ingrediente
from .forms import IngredienteForm


@login_required
def index(request):
    ingredientes = Ingrediente.objects.all()
    template = loader.get_template('ingredientes/ingrediente_list.html')
    return HttpResponse(template.render({'ingredientes': ingredientes}, request))


@login_required
def detail(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    template = loader.get_template('ingredientes/ingrediente_detail.html')
    return HttpResponse(template.render({'ingrediente': ingrediente}, request))


@login_required
@permission_required('ingredientes.add_ingrediente', raise_exception=True)
def add(request):
    if request.method == 'POST':
        form = IngredienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ingrediente cadastrado com sucesso.')
            return redirect('ingredientes:index')
    else:
        form = IngredienteForm()

    template = loader.get_template('ingredientes/ingrediente_form.html')
    return HttpResponse(template.render({'form': form, 'titulo': 'Novo Ingrediente'}, request))


@login_required
@permission_required('ingredientes.change_ingrediente', raise_exception=True)
def edit(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        form = IngredienteForm(request.POST, instance=ingrediente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ingrediente atualizado com sucesso.')
            return redirect('ingredientes:index')
    else:
        form = IngredienteForm(instance=ingrediente)

    template = loader.get_template('ingredientes/ingrediente_form.html')
    return HttpResponse(
        template.render(
            {'form': form, 'ingrediente': ingrediente, 'titulo': 'Editar Ingrediente'},
            request,
        )
    )


@login_required
@permission_required('ingredientes.delete_ingrediente', raise_exception=True)
def delete(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        ingrediente.delete()
        messages.success(request, 'Ingrediente excluído com sucesso.')
        return redirect('ingredientes:index')

    template = loader.get_template('ingredientes/ingrediente_delete.html')
    return HttpResponse(template.render({'ingrediente': ingrediente}, request))
