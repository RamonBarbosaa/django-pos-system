# Sistema de PDV em Django

[English](README.md) · **Português**

Sistema de ponto de venda e controle de estoque para pequenas lojas de informática, construído com Django. O fluxo foi pensado para ser simples e rápido: encontrar o produto, registrar a venda e manter estoque e faturamento atualizados automaticamente.

## Funcionalidades

- **Autenticação obrigatória** — as telas de produtos e vendas são protegidas com o `login_required` do Django.
- **Busca de produtos** — filtro do catálogo por nome na tela principal.
- **Venda em um clique** — registrar a venda baixa o estoque e grava a transação com o preço atual.
- **Proteção contra estoque zerado** — vendas são bloqueadas com aviso quando o estoque chega a zero.
- **Resumo de vendas** — a tela principal mostra o faturamento total e as 10 vendas mais recentes.
- **Admin do Django** — cadastro e gestão de produtos e vendas pela interface administrativa.

## Tecnologias

- Python 3.12
- Django 6
- SQLite (banco de desenvolvimento)
- Templates do Django (interface renderizada no servidor)

## Estrutura do projeto

```text
setup/    Configurações do projeto e URLs principais
vendas/   App de vendas: models (Produto, Venda), views, templates e testes
```

## Como executar

```bash
git clone https://github.com/RamonBarbosaa/django-pos-system.git
cd django-pos-system

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
cp .env.example .env            # depois defina uma SECRET_KEY de verdade

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Acesse http://127.0.0.1:8000/produtos/ e entre com o usuário criado. Os produtos são cadastrados no admin, em http://127.0.0.1:8000/admin/.

## Configuração

As configurações são lidas de variáveis de ambiente (veja `.env.example`):

| Variável | Finalidade | Padrão |
| --- | --- | --- |
| `SECRET_KEY` | Chave secreta do Django | valor de desenvolvimento |
| `DEBUG` | Modo debug (`True`/`False`) | `False` |
| `ALLOWED_HOSTS` | Lista de hosts separados por vírgula | `localhost,127.0.0.1` |

## Testes

```bash
python manage.py test
```

A suíte cobre proteção por autenticação, baixa de estoque na venda, registro da transação e bloqueio por estoque zerado.

## Próximos passos

- Carrinho com vários itens por venda
- Relatórios de vendas por período com gráficos
- Categorias de produtos e suporte a código de barras
- Deploy com PostgreSQL

## Autor

**Ramon Barbosa** — desenvolvedor Python/Django focado em dados e sistemas web, no Brasil e aberto a vagas remotas.
[GitHub](https://github.com/RamonBarbosaa) · [LinkedIn](https://www.linkedin.com/in/ramon-barbosa-97b89825b)
