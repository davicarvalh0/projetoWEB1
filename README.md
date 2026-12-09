# Sushi.py

Sistema web para gerenciar uma loja de sushi, feito em Django como trabalho final da disciplina de Linguagem de Programação para Web I (ADS).

O sistema permite cadastrar categorias, produtos, ingredientes, clientes e pedidos. Só usuários logados acessam os cadastros, e só quem está no grupo **Funcionários** pode cadastrar, editar e excluir.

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
   git clone https://github.com/davicarvalh0/projetoWEB1.git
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

5. Carregue os dados de teste (grupo, usuários e cadastros de exemplo):

   ```bash
   python manage.py loaddata dados_iniciais.json
   ```

6. Rode o servidor:

   ```bash
   python manage.py runserver
   ```

   O sistema fica em http://127.0.0.1:8000 e o admin em http://127.0.0.1:8000/admin.

## Dados de teste

O arquivo `dados_iniciais.json` (carregado no passo 5) já traz o grupo **Funcionários**, com todas as permissões (adicionar, editar, excluir e ver) de categoria, produto, ingrediente, cliente, pedido e item pedido.

Ele traz também estes usuários:

| Usuário | Senha | Perfil | Pode ver listas e detalhes | Pode cadastrar, editar e excluir |
|---|---|---|---|---|
| `admin` | `sushi123` | Superusuário (acessa o `/admin`) | Sim | Sim |
| `funcionario` | `sushi123` | Grupo Funcionários | Sim | Sim |
| `visitante` | `sushi123` | Sem grupo | Sim | Não (recebe 403) |

Quem não está logado é levado para a página de login.

Além disso, o arquivo vem com cadastros de exemplo: 5 categorias, 10 ingredientes, 9 produtos, 4 clientes e 5 pedidos com itens.

As senhas acima são só para teste local.

## Estrutura do projeto

```
config/              configurações e URLs principais
contas/              login e logout
cardapio/            Categoria e Produto
ingredientes/        Ingrediente
clientes/            Cliente
pedidos/             Pedido e ItemPedido
templates/           base.html e templates das páginas
static/              CSS, JS, imagens e bibliotecas do template
media/               fotos dos produtos
dados_iniciais.json  dados de teste (grupo, usuários e cadastros)
```

## Créditos

Layout baseado no template [Yummy](https://bootstrapmade.com/yummy-bootstrap-restaurant-website-template/), da [BootstrapMade](https://bootstrapmade.com/), usado conforme a [licença](https://bootstrapmade.com/license/) do autor.

Fotos dos produtos do [Wikimedia Commons](https://commons.wikimedia.org/). Autores e licenças estão em `media/produtos/CREDITS.txt`.
