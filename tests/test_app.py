import unittest
from app import app


class AppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_inicio(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('¡Hola, Mundo!', response.get_data(as_text=True).replace('<span>', '').replace('</span>', ''))

    def test_health(self):
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['status'], 'ok')

    def test_estilos(self):
        response = self.client.get('/static/styles.css')
        self.assertEqual(response.status_code, 200)
        response.close()


if __name__ == '__main__':
    unittest.main()
