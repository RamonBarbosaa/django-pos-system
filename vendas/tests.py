from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Produto, Venda


class VendasViewsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="ramon", password="test-pass-123")
        self.produto = Produto.objects.create(
            nome="SSD 512GB",
            preco=Decimal("349.90"),
            quantidade_estoque=3,
        )

    def test_product_list_requires_login(self):
        response = self.client.get(reverse("lista_produtos"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response.url)

    def test_sale_decrements_stock_and_records_transaction(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("vender_item", args=[self.produto.id]))

        self.assertRedirects(response, reverse("lista_produtos"))
        self.produto.refresh_from_db()
        self.assertEqual(self.produto.quantidade_estoque, 2)

        venda = Venda.objects.get()
        self.assertEqual(venda.produto, self.produto)
        self.assertEqual(venda.valor_venda, Decimal("349.90"))

    def test_out_of_stock_product_cannot_be_sold(self):
        self.produto.quantidade_estoque = 0
        self.produto.save()
        self.client.force_login(self.user)

        self.client.get(reverse("vender_item", args=[self.produto.id]))

        self.produto.refresh_from_db()
        self.assertEqual(self.produto.quantidade_estoque, 0)
        self.assertEqual(Venda.objects.count(), 0)

    def test_product_search_filters_by_name(self):
        Produto.objects.create(nome="Teclado mecânico", preco=Decimal("199.90"), quantidade_estoque=5)
        self.client.force_login(self.user)

        response = self.client.get(reverse("lista_produtos"), {"pesquisa": "ssd"})

        self.assertContains(response, "SSD 512GB")
        self.assertNotContains(response, "Teclado mecânico")
