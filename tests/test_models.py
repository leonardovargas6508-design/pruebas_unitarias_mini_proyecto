import unittest
from app import app, db
from models import Juego


class ModelTestCase(unittest.TestCase):
    def setUp(self):
        # Configure app for testing with an in-memory SQLite DB
        app.config.update(
            TESTING=True,
            WTF_CSRF_ENABLED=False,
            # Mantener la BD configurada en app.py (MySQL) sin cambiar a SQLite
        )
        self.app = app
        self.ctx = self.app.app_context()
        self.ctx.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.ctx.pop()

    def test_juego_creation(self):
        j = Juego(nombre='Test', descripcion='Desc', precio=9.99)
        db.session.add(j)
        db.session.commit()
        self.assertEqual(Juego.query.count(), 1)


if __name__ == '__main__':
    unittest.main()
