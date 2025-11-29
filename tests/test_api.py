import unittest
import json
from app import app, db
from models import Juego


class APITestCase(unittest.TestCase):
    def setUp(self):
        app.config.update(
            TESTING=True,
            WTF_CSRF_ENABLED=False,
            # Mantener la BD MySQL configurada en app.py
        )
        self.app = app
        self.client = self.app.test_client()
        self.ctx = self.app.app_context()
        self.ctx.push()
        db.create_all()
        db.session.add(Juego(nombre='X', descripcion='Y', precio=1.23))
        db.session.commit()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.ctx.pop()

    def test_get_juegos(self):
        resp = self.client.get('/api/juegos')
        self.assertEqual(resp.status_code, 200)
        data = json.loads(resp.data)
        # Expect list of juegos from API
        self.assertIsInstance(data, list)
        self.assertGreaterEqual(len(data), 1)


if __name__ == '__main__':
    unittest.main()
