import unittest
from app import app
class APITests(unittest.TestCase):
    def setUp(self): self.client=app.test_client()
    def test_daily(self):
        a=self.client.get('/api/daily').get_json(); self.assertEqual(a,self.client.get('/api/daily').get_json())
    def test_practice(self): self.assertNotEqual(self.client.get('/api/practice').get_json()['id'],self.client.get('/api/practice').get_json()['id'])
    def test_move(self):
        self.assertEqual(self.client.post('/api/move',json={'current':'cold','word':'cord'}).status_code,200)
        self.assertEqual(self.client.post('/api/move',json={'current':'cold','word':'warm'}).status_code,400)
    def test_hint(self): self.assertEqual(self.client.post('/api/hint',json={'current':'cold','target':'warm'}).status_code,200)
    def test_home(self): self.assertEqual(self.client.get('/').status_code,200)
