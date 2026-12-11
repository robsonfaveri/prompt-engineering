from datetime import date, timedelta
from unittest import TestCase
from uuid import UUID

from fastapi.testclient import TestClient

from main import app


class TestItems(TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.addCleanup(self.client.close)
        self.item = {
            "nome": "á" * 25,
            "valor": 19.9,
            "data": date.today().isoformat(),
        }

    def test_retorna_item_validado_com_uuid_novo(self):
        primeira = self.client.post("/items", json=self.item)
        segunda = self.client.post("/items", json=self.item)
        self.assertEqual(primeira.status_code, 201)
        self.assertEqual(segunda.status_code, 201)

        corpo = primeira.json()
        identificador = UUID(corpo.pop("uuid"))
        self.assertEqual(identificador.version, 4)
        self.assertEqual(corpo, self.item)
        self.assertNotEqual(str(identificador), segunda.json()["uuid"])

    def test_rejeita_campos_invalidos(self):
        casos = [
            ("nome", "a" * 26),
            ("nome", 123),
            ("valor", "19.9"),
            ("valor", True),
            ("data", (date.today() + timedelta(days=1)).isoformat()),
            ("data", "2024-02-30"),
            ("data", "2024-01-15T00:00:00"),
            ("data", 0),
        ]
        for campo, valor in casos:
            with self.subTest(campo=campo, valor=valor):
                resposta = self.client.post("/items", json={**self.item, campo: valor})
                self.assertEqual(resposta.status_code, 422)
                self.assertIn(["body", campo], [erro["loc"] for erro in resposta.json()["detail"]])

    def test_rejeita_campos_ausentes(self):
        for campo in self.item:
            with self.subTest(campo=campo):
                dados = self.item.copy()
                del dados[campo]
                resposta = self.client.post("/items", json=dados)
                self.assertEqual(resposta.status_code, 422)
                self.assertIn(["body", campo], [erro["loc"] for erro in resposta.json()["detail"]])
