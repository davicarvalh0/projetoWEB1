from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse

from .models import Ingrediente


User = get_user_model()


class IngredienteModelTests(TestCase):
    def test_str_retorna_nome(self):
        ingrediente = Ingrediente.objects.create(
            nome='Salmão',
            alergeno=True,
            disponivel=True,
        )
        self.assertEqual(str(ingrediente), 'Salmão')


class IngredienteCrudViewsTests(TestCase):
    def setUp(self):
        self.ingrediente = Ingrediente.objects.create(
            nome='Arroz Japonês',
            alergeno=False,
            disponivel=True,
        )
        self.user_sem_perm = User.objects.create_user(
            username='leitor',
            password='123',
        )
        self.user_com_perm = User.objects.create_user(
            username='funcionario',
            password='123',
        )
        perms = Permission.objects.filter(
            content_type__app_label='ingredientes',
            codename__in=[
                'add_ingrediente',
                'change_ingrediente',
                'delete_ingrediente',
            ],
        )
        self.user_com_perm.user_permissions.add(*perms)

    def test_anonimo_redireciona_para_login(self):
        urls = [
            reverse('ingredientes:index'),
            reverse('ingredientes:detail', args=[self.ingrediente.pk]),
            reverse('ingredientes:add'),
            reverse('ingredientes:edit', args=[self.ingrediente.pk]),
            reverse('ingredientes:delete', args=[self.ingrediente.pk]),
        ]
        login_url = reverse('contas:login')
        for url in urls:
            response = self.client.get(url)
            self.assertRedirects(response, f'{login_url}?next={url}')

    def test_usuario_sem_permissao_acessa_leitura_e_recebe_403_na_escrita(self):
        self.client.force_login(self.user_sem_perm)

        self.assertEqual(self.client.get(reverse('ingredientes:index')).status_code, 200)
        self.assertEqual(
            self.client.get(reverse('ingredientes:detail', args=[self.ingrediente.pk])).status_code,
            200,
        )
        self.assertEqual(self.client.get(reverse('ingredientes:add')).status_code, 403)
        self.assertEqual(
            self.client.get(reverse('ingredientes:edit', args=[self.ingrediente.pk])).status_code,
            403,
        )
        self.assertEqual(
            self.client.get(reverse('ingredientes:delete', args=[self.ingrediente.pk])).status_code,
            403,
        )

    def test_crud_completo_com_permissoes(self):
        self.client.force_login(self.user_com_perm)

        # Create
        add_url = reverse('ingredientes:add')
        response = self.client.post(
            add_url,
            {'nome': 'Gergelim', 'alergeno': True, 'disponivel': True},
            follow=True,
        )
        self.assertRedirects(response, reverse('ingredientes:index'))
        self.assertContains(response, 'Ingrediente cadastrado com sucesso.')
        novo = Ingrediente.objects.get(nome='Gergelim')
        self.assertTrue(novo.alergeno)

        # Detail
        detail_response = self.client.get(reverse('ingredientes:detail', args=[novo.pk]))
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'Gergelim')

        # Edit
        edit_url = reverse('ingredientes:edit', args=[novo.pk])
        edit_response = self.client.post(
            edit_url,
            {'nome': 'Gergelim Torrado', 'alergeno': True, 'disponivel': False},
            follow=True,
        )
        self.assertRedirects(edit_response, reverse('ingredientes:index'))
        self.assertContains(edit_response, 'Ingrediente atualizado com sucesso.')
        novo.refresh_from_db()
        self.assertEqual(novo.nome, 'Gergelim Torrado')
        self.assertFalse(novo.disponivel)

        # Delete
        delete_url = reverse('ingredientes:delete', args=[novo.pk])
        delete_response = self.client.post(delete_url, follow=True)
        self.assertRedirects(delete_response, reverse('ingredientes:index'))
        self.assertContains(delete_response, 'Ingrediente excluído com sucesso.')
        self.assertFalse(Ingrediente.objects.filter(pk=novo.pk).exists())

    def test_menu_home_contem_link_ingredientes(self):
        response = self.client.get(reverse('contas:index'))
        self.assertContains(response, f'href="{reverse("ingredientes:index")}"')
