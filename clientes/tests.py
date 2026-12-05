from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse

from .models import Cliente


User = get_user_model()


class ClienteModelTests(TestCase):
    def test_str_retorna_nome_e_preenche_data_cadastro(self):
        cliente = Cliente.objects.create(
            nome='Ana Silva',
            telefone='(11) 99999-0000',
            endereco='Rua A, 100',
            email='ana@example.com',
        )
        self.assertEqual(str(cliente), 'Ana Silva')
        self.assertIsNotNone(cliente.data_cadastro)


class ClienteCrudViewsTests(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nome='Carlos Souza',
            telefone='(11) 98888-1111',
            endereco='Av. Central, 200',
            email='carlos@example.com',
        )
        self.user_sem_perm = User.objects.create_user(
            username='leitor_clientes',
            password='123',
        )
        self.user_com_perm = User.objects.create_user(
            username='funcionario_clientes',
            password='123',
        )
        perms = Permission.objects.filter(
            content_type__app_label='clientes',
            codename__in=[
                'add_cliente',
                'change_cliente',
                'delete_cliente',
            ],
        )
        self.user_com_perm.user_permissions.add(*perms)

    def test_anonimo_redireciona_para_login(self):
        urls = [
            reverse('clientes:index'),
            reverse('clientes:detail', args=[self.cliente.pk]),
            reverse('clientes:add'),
            reverse('clientes:edit', args=[self.cliente.pk]),
            reverse('clientes:delete', args=[self.cliente.pk]),
        ]
        login_url = reverse('contas:login')
        for url in urls:
            response = self.client.get(url)
            self.assertRedirects(response, f'{login_url}?next={url}')

    def test_usuario_sem_permissao_acessa_leitura_e_recebe_403_na_escrita(self):
        self.client.force_login(self.user_sem_perm)

        self.assertEqual(self.client.get(reverse('clientes:index')).status_code, 200)
        self.assertEqual(
            self.client.get(reverse('clientes:detail', args=[self.cliente.pk])).status_code,
            200,
        )
        self.assertEqual(self.client.get(reverse('clientes:add')).status_code, 403)
        self.assertEqual(
            self.client.get(reverse('clientes:edit', args=[self.cliente.pk])).status_code,
            403,
        )
        self.assertEqual(
            self.client.get(reverse('clientes:delete', args=[self.cliente.pk])).status_code,
            403,
        )

    def test_crud_completo_com_permissoes(self):
        self.client.force_login(self.user_com_perm)

        # Create
        add_url = reverse('clientes:add')
        response = self.client.post(
            add_url,
            {
                'nome': 'Marina Costa',
                'telefone': '(11) 97777-2222',
                'endereco': 'Rua das Flores, 50',
                'email': 'marina@example.com',
            },
            follow=True,
        )
        self.assertRedirects(response, reverse('clientes:index'))
        self.assertContains(response, 'Cliente cadastrado com sucesso.')
        novo = Cliente.objects.get(nome='Marina Costa')

        # Detail
        detail_response = self.client.get(reverse('clientes:detail', args=[novo.pk]))
        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, 'Rua das Flores, 50')

        # Edit
        edit_url = reverse('clientes:edit', args=[novo.pk])
        edit_response = self.client.post(
            edit_url,
            {
                'nome': 'Marina Costa Lima',
                'telefone': '(11) 96666-3333',
                'endereco': 'Rua Nova, 75',
                'email': 'marina.lima@example.com',
            },
            follow=True,
        )
        self.assertRedirects(edit_response, reverse('clientes:index'))
        self.assertContains(edit_response, 'Cliente atualizado com sucesso.')
        novo.refresh_from_db()
        self.assertEqual(novo.nome, 'Marina Costa Lima')
        self.assertEqual(novo.endereco, 'Rua Nova, 75')

        # Delete
        delete_url = reverse('clientes:delete', args=[novo.pk])
        delete_response = self.client.post(delete_url, follow=True)
        self.assertRedirects(delete_response, reverse('clientes:index'))
        self.assertContains(delete_response, 'Cliente excluído com sucesso.')
        self.assertFalse(Cliente.objects.filter(pk=novo.pk).exists())

    def test_menu_home_contem_link_clientes(self):
        response = self.client.get(reverse('contas:index'))
        self.assertContains(response, f'href="{reverse("clientes:index")}"')
