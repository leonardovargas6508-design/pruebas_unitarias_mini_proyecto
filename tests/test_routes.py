import unittest
from app import app, db


class RoutesTestCase(unittest.TestCase):
    def setUp(self):
        app.config.update(
            TESTING=True,
            WTF_CSRF_ENABLED=False,
            # Mantener la BD de MySQL definida en app.py
        )
        self.app = app
        self.client = self.app.test_client()
        self.ctx = self.app.app_context()
        self.ctx.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.ctx.pop()

    def test_index_access(self):
        resp = self.client.get('/')
        # La ruta '/' está protegida por login_required, debe redirigir a login
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/auth/login', resp.headers.get('Location', ''))

    def test_usuarios_requires_login(self):
        resp = self.client.get('/usuarios')
        self.assertEqual(resp.status_code, 302)
        self.assertIn('/auth/login', resp.headers.get('Location', ''))


if __name__ == '__main__':
    unittest.main()
