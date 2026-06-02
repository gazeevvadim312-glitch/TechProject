import unittest
from database import DatabaseSingleton

class TestDatabase(unittest.TestCase):
    def setUp(self):
        self.db = DatabaseSingleton()

    def test_hash_function(self):
        """Проверяем, что SHA-384 работает как надо"""
        password = "test"
        hashed = self.db._hash_password(password)
        # Хеш SHA-384 всегда имеет фиксированную длину (96 символов в hex)
        self.assertEqual(len(hashed), 96)
        
    def test_registration(self):
        """Проверяем регистрацию"""
        res = self.db.register_user("tester", "123")
        self.assertTrue(res)

if __name__ == '__main__':
    unittest.main()