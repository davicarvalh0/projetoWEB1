from django.http import HttpResponse
from django.template import loader
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from .models import Pedido
from .forms import PedidoForm, ItemPedidoFormSet

@login_required
def index(request):
    pedidos = Pedido.objects.all().order_by('-data_hora')
    template = loader.get_template('pedidos/pedido_list.html')
    return HttpResponse(template.render({'pedidos': pedidos}, request))


@login_required
def detail(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    itens = pedido.itens.all()
    total = sum(item.quantidade * item.preco_unitario for item in itens)
    template = loader.get_template('pedidos/pedido_detail.html')
    return HttpResponse(
        template.render({'pedido': pedido, 'itens': itens, 'total': total}, request)
    )


def salvar_itens(formset):
    itens = formset.save(commit=False)
    for item in formset.deleted_objects:
        item.delete()
    for item in itens:
        item.preco_unitario = item.produto.preco
        item.save()


@login_required
@permission_required('pedidos.add_pedido', raise_exception=True)
def add(request):
    if request.method == 'POST':
        form = PedidoForm(request.POST)
        formset = ItemPedidoFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            pedido = form.save()
            formset.instance = pedido
            salvar_itens(formset)
            messages.success(request, 'Pedido cadastrado com sucesso.')
            return redirect('pedidos:index')
    else:
        form = PedidoForm()
        formset = ItemPedidoFormSet()

    template = loader.get_template('pedidos/pedido_form.html')
    return HttpResponse(
        template.render(
            {'form': form, 'formset': formset, 'titulo': 'Novo Pedido'},
            request,
        )
    )


@login_required
@permission_required('pedidos.change_pedido', raise_exception=True)
def edit(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == 'POST':
        form = PedidoForm(request.POST, instance=pedido)
        formset = ItemPedidoFormSet(request.POST, instance=pedido)
        if form.is_valid() and formset.is_valid():
            form.save()
            salvar_itens(formset)
            messages.success(request, 'Pedido atualizado com sucesso.')
            return redirect('pedidos:index')
    else:
        form = PedidoForm(instance=pedido)
        formset = ItemPedidoFormSet(instance=pedido)

    template = loader.get_template('pedidos/pedido_form.html')
    return HttpResponse(
        template.render(
            {'form': form, 'formset': formset, 'pedido': pedido, 'titulo': 'Editar Pedido'},
            request,
        )
    )


@login_required
@permission_required('pedidos.delete_pedido', raise_exception=True)
def delete(request, pk):
    pedido = get_object_or_404(Pedido, pk=pk)
    if request.method == 'POST':
        pedido.delete()
        messages.success(request, 'Pedido excluído com sucesso.')
        return redirect('pedidos:index')

    template = loader.get_template('pedidos/pedido_delete.html')
    return HttpResponse(template.render({'pedido': pedido}, request))