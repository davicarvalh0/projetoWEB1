# Sushi.py

Sistema web para gerenciar uma loja de sushi, feito em Django como trabalho final da disciplina de Linguagem de Programação para Web I (ADS).

O sistema permite cadastrar categorias, produtos, ingredientes, clientes e pedidos. Só usuários logados acessam as páginas, e só quem está no grupo **Funcionários** pode cadastrar, editar e excluir.

## Integrantes

| Integrante | Responsabilidade |
|---|---|
| Geovanni Martins | Categoria e Produto (app `cardapio`) |
| Andreas Gunther | Ingrediente e Cliente (apps `ingredientes` e `clientes`) |
| Davi Carvalho | Estrutura inicial, login/logout (app `contas`), Pedido e ItemPedido (app `pedidos`), grupo Funcionários e README |

## Tecnologias

- Python 3.14
- Django 6.1
- SQLite
- Bootstrap 5 (template Yummy)

## Funcionalidades

- Login e logout
- CRUD de Categoria
- CRUD de Produto, com seus ingredientes
- CRUD de Ingrediente
- CRUD de Cliente
- CRUD de Pedido, com os itens cadastrados na mesma tela e o total calculado no detalhe
- Controle de acesso com `@login_required` e `@permission_required`

## Diagrama de classes

![Diagrama de classes](diagrama_classes.png)

Relacionamentos:

- **Categoria → Produto:** 1:N
- **Cliente → Pedido:** 1:N
- **Produto ↔ Ingrediente:** N:N
- **Pedido ↔ Produto:** N:N através de `ItemPedido`, que guarda a quantidade e o preço unitário

## Como rodar o projeto

1. Clone o repositório e entre na pasta:

   ```bash
   git clone git@github.com:davicarvalh0/projetoWEB1.git
   cd projetoWEB1
   ```

2. Crie e ative o ambiente virtual:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   No Windows, ative com `venv\Scripts\activate`.

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Crie o banco de dados:

   ```bash
   python manage.py migrate
   ```

5. Crie um superusuário para acessar o admin:

   ```bash
   python manage.py createsuperuser
   ```

6. Rode o servidor:

   ```bash
   python manage.py runserver
   ```

   O sistema fica em http://127.0.0.1:8000 e o admin em http://127.0.0.1:8000/admin.

## Grupo Funcionários e usuários de teste

O banco de dados não vai para o repositório, então o grupo e os usuários de teste precisam ser criados pelo admin:

1. Entre em `/admin` com o superusuário.
2. Em **Grupos → Adicionar**, crie o grupo `Funcionários` com todas as permissões (adicionar, editar, excluir e ver) de:
   - cardapio | categoria
   - cardapio | produto
   - ingredientes | ingrediente
   - clientes | cliente
   - pedidos | pedido
   - pedidos | item pedido
3. Em **Usuários → Adicionar**, crie:
   - `funcionario`, no grupo `Funcionários`
   - `visitante`, sem nenhum grupo

Nenhum dos dois deve ser marcado como membro da equipe ou superusuário.

Com isso:

| Usuário | Pode ver as listas e os detalhes | Pode cadastrar, editar e excluir |
|---|---|---|
| `funcionario` | Sim | Sim |
| `visitante` | Sim | Não (recebe 403) |
| Sem login | Não (vai para a página de login) | Não |

## Estrutura do projeto

```
config/          configurações e URLs principais
contas/          login e logout
cardapio/        Categoria e Produto
ingredientes/    Ingrediente
clientes/        Cliente
pedidos/         Pedido e ItemPedido
templates/       base.html e templates das páginas
static/          CSS, JS, imagens e bibliotecas do template
```

## Créditos

Layout baseado no template [Yummy](https://bootstrapmade.com/yummy-bootstrap-restaurant-website-template/), da [BootstrapMade](https://bootstrapmade.com/), usado conforme a [licença](https://bootstrapmade.com/license/) do autor.
