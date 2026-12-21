import unittest

import app
import app_corrigido

INJECAO = "admin' --"


class TesteLogin(unittest.TestCase):
    def test_vulneravel_aceita_injecao(self):
        self.assertTrue(app.login(app.criar_banco(), INJECAO, "qualquer"))

    def test_corrigido_bloqueia_injecao(self):
        db = app_corrigido.criar_banco()
        self.assertFalse(app_corrigido.login(db, INJECAO, "qualquer"))
        self.assertFalse(app_corrigido.login(db, "admin", "' OR '1'='1"))

    def test_corrigido_aceita_senha_certa(self):
        db = app_corrigido.criar_banco()
        self.assertTrue(app_corrigido.login(db, "admin", "senha-de-laboratorio"))


if __name__ == "__main__":
    unittest.main()
