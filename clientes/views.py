from django.http import HttpResponse
from django.template import loader
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from .models import Cliente
from .forms import ClienteForm


@login_required
def index(request):
    clientes = Cliente.objects.all()
    template = loader.get_template('clientes/cliente_list.html')
    return HttpResponse(template.render({'clientes': clientes}, request))


@login_required
def detail(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    template = loader.get_template('clientes/cliente_detail.html')
    return HttpResponse(template.render({'cliente': cliente}, request))


@login_required
@permission_required('clientes.add_cliente', raise_exception=True)
def add(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente cadastrado com sucesso.')
            return redirect('clientes:index')
    else:
        form = ClienteForm()

    template = loader.get_template('clientes/cliente_form.html')
    return HttpResponse(template.render({'form': form, 'titulo': 'Novo Cliente'}, request))


@login_required
@permission_required('clientes.change_cliente', raise_exception=True)
def edit(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente atualizado com sucesso.')
            return redirect('clientes:index')
    else:
        form = ClienteForm(instance=cliente)

    template = loader.get_template('clientes/cliente_form.html')
    return HttpResponse(
        template.render(
            {'form': form, 'cliente': cliente, 'titulo': 'Editar Cliente'},
            request,
        )
    )


@login_required
@permission_required('clientes.delete_cliente', raise_exception=True)
def delete(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.delete()
        messages.success(request, 'Cliente excluído com sucesso.')
        return redirect('clientes:index')

    template = loader.get_template('clientes/cliente_delete.html')
    return HttpResponse(template.render({'cliente': cliente}, request))
