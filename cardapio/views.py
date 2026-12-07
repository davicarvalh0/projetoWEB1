from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CategoriaForm, ProdutoForm
from .models import Categoria, Produto


@login_required
def categoria_index(request):
    categorias = Categoria.objects.all()
    return render(
        request,
        "cardapio/categoria_list.html",
        {"categorias": categorias},
    )


@login_required
def categoria_detail(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    return render(
        request,
        "cardapio/categoria_detail.html",
        {"categoria": categoria},
    )


@login_required
@permission_required("cardapio.add_categoria", raise_exception=True)
def categoria_add(request):
    form = CategoriaForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        categoria = form.save()
        messages.success(request, "Categoria criada com sucesso.")
        return redirect("cardapio:categoria_detail", pk=categoria.pk)
    return render(
        request,
        "cardapio/categoria_form.html",
        {"form": form, "titulo": "Adicionar categoria"},
    )


@login_required
@permission_required("cardapio.change_categoria", raise_exception=True)
def categoria_edit(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    form = CategoriaForm(request.POST or None, instance=categoria)
    if request.method == "POST" and form.is_valid():
        categoria = form.save()
        messages.success(request, "Categoria atualizada com sucesso.")
        return redirect("cardapio:categoria_detail", pk=categoria.pk)
    return render(
        request,
        "cardapio/categoria_form.html",
        {"form": form, "titulo": "Editar categoria", "categoria": categoria},
    )


@login_required
@permission_required("cardapio.delete_categoria", raise_exception=True)
def categoria_delete(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        categoria.delete()
        messages.success(request, "Categoria excluída com sucesso.")
        return redirect("cardapio:categoria_index")
    return render(
        request,
        "cardapio/categoria_confirm_delete.html",
        {"categoria": categoria},
    )


@login_required
def produto_index(request):
    produtos = Produto.objects.select_related("categoria").all()
    return render(
        request,
        "cardapio/produto_list.html",
        {"produtos": produtos},
    )


@login_required
def produto_detail(request, pk):
    produto = get_object_or_404(
        Produto.objects.select_related("categoria").prefetch_related(
            "ingredientes"
        ),
        pk=pk,
    )
    return render(
        request,
        "cardapio/produto_detail.html",
        {"produto": produto},
    )


@login_required
@permission_required("cardapio.add_produto", raise_exception=True)
def produto_add(request):
    form = ProdutoForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        produto = form.save()
        messages.success(request, "Produto criado com sucesso.")
        return redirect("cardapio:produto_detail", pk=produto.pk)
    return render(
        request,
        "cardapio/produto_form.html",
        {"form": form, "titulo": "Adicionar produto"},
    )


@login_required
@permission_required("cardapio.change_produto", raise_exception=True)
def produto_edit(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    form = ProdutoForm(
        request.POST or None,
        request.FILES or None,
        instance=produto,
    )
    if request.method == "POST" and form.is_valid():
        produto = form.save()
        messages.success(request, "Produto atualizado com sucesso.")
        return redirect("cardapio:produto_detail", pk=produto.pk)
    return render(
        request,
        "cardapio/produto_form.html",
        {"form": form, "titulo": "Editar produto", "produto": produto},
    )


@login_required
@permission_required("cardapio.delete_produto", raise_exception=True)
def produto_delete(request, pk):
    produto = get_object_or_404(Produto, pk=pk)
    if request.method == "POST":
        produto.delete()
        messages.success(request, "Produto excluído com sucesso.")
        return redirect("cardapio:produto_index")
    return render(
        request,
        "cardapio/produto_confirm_delete.html",
        {"produto": produto},
    )
