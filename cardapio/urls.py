from django.urls import path

from . import views

app_name = "cardapio"

urlpatterns = [
    path("categorias/", views.categoria_index, name="categoria_index"),
    path("categorias/adicionar/", views.categoria_add, name="categoria_add"),
    path(
        "categorias/<int:pk>/",
        views.categoria_detail,
        name="categoria_detail",
    ),
    path(
        "categorias/<int:pk>/editar/",
        views.categoria_edit,
        name="categoria_edit",
    ),
    path(
        "categorias/<int:pk>/excluir/",
        views.categoria_delete,
        name="categoria_delete",
    ),
    path("produtos/", views.produto_index, name="produto_index"),
    path("produtos/adicionar/", views.produto_add, name="produto_add"),
    path("produtos/<int:pk>/", views.produto_detail, name="produto_detail"),
    path("produtos/<int:pk>/editar/", views.produto_edit, name="produto_edit"),
    path(
        "produtos/<int:pk>/excluir/",
        views.produto_delete,
        name="produto_delete",
    ),
]
