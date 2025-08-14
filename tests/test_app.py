import unittest
from app.main import app

class FlaskTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_home(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Flask API!', response.data)

    def test_get_data(self):
        response = self.app.post('/data', json={"key": "value"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'received_data', response.data)

    def test_get_data_no_json(self):
        response = self.app.post('/data')
        self.assertEqual(response.status_code, 400)
        self.assertIn(b'No data provided', response.data)

if __name__ == '__main__':
    unittest.main()