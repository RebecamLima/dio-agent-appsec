# security-lab/test_fixed_login.py
import unittest

from fixed_login import Auth

ADMIN_PASSWORD = "***"


class TestFixedAuth(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.auth = Auth(ADMIN_PASSWORD)

    @classmethod
    def tearDownClass(cls):
        cls.auth.close()

    def test_valid_login(self):
        self.assertTrue(self.auth.login("admin", ADMIN_PASSWORD))

    def test_wrong_password(self):
        self.assertFalse(self.auth.login("admin", "senha-errada"))

    def test_unknown_user(self):
        self.assertFalse(self.auth.login("nao-existe", ADMIN_PASSWORD))

    def test_sql_injection_tautology(self):
        self.assertFalse(self.auth.login("admin' OR '1'='1", "qualquer"))

    def test_sql_injection_comment(self):
        self.assertFalse(self.auth.login("admin' --", "qualquer"))

    def test_sql_injection_union(self):
        self.assertFalse(self.auth.login("' UNION SELECT 'x' --", "qualquer"))

    def test_sql_injection_in_password(self):
        self.assertFalse(self.auth.login("admin", "' OR '1'='1"))

    def test_special_characters_in_password(self):
        self.assertTrue(self.auth.login("admin", ADMIN_PASSWORD))
        self.assertFalse(self.auth.login("admin", ADMIN_PASSWORD + "x"))

    def test_empty_credentials(self):
        self.assertFalse(self.auth.login("", ""))
        self.assertFalse(self.auth.login("admin", ""))
        self.assertFalse(self.auth.login("", ADMIN_PASSWORD))

    def test_non_string_credentials(self):
        self.assertFalse(self.auth.login(None, ADMIN_PASSWORD))  # type: ignore[arg-type]
        self.assertFalse(self.auth.login("admin", None))  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()