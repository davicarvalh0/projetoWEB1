from io import BytesIO
from uuid import uuid4

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from PIL import Image

from .models import Categoria, Produto


class ProdutoFotoUploadTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.user = user_model.objects.create_user(
            username="cardapio-editor",
            password="test-password",
        )
        permission = Permission.objects.get(
            content_type__app_label="cardapio",
            codename="add_produto",
        )
        self.user.user_permissions.add(permission)

    def test_create_product_uploads_and_displays_photo(self):
        categoria = Categoria.objects.create(
            nome="Pratos",
            descricao="Pratos principais",
        )
        image_buffer = BytesIO()
        Image.new("RGB", (1, 1), color="red").save(image_buffer, format="PNG")
        image_file = SimpleUploadedFile(
            f"produto-{uuid4().hex}.png",
            image_buffer.getvalue(),
            content_type="image/png",
        )
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("cardapio:produto_add"),
            {
                "nome": "Sushi",
                "descricao": "Porção de sushi",
                "preco": "25.50",
                "quantidade_pecas": "8",
                "disponivel": "on",
                "categoria": categoria.pk,
                "foto": image_file,
            },
        )

        self.assertEqual(response.status_code, 302)
        produto = Produto.objects.get(nome="Sushi")
        self.addCleanup(produto.foto.delete, save=False)
        self.assertTrue(produto.foto.name.startswith("produtos/"))
        self.assertTrue(produto.foto.storage.exists(produto.foto.name))

        detail_response = self.client.get(
            reverse("cardapio:produto_detail", kwargs={"pk": produto.pk})
        )
        self.assertContains(detail_response, produto.foto.url)

        list_response = self.client.get(reverse("cardapio:produto_index"))
        self.assertContains(list_response, produto.foto.url)
