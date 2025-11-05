import unittest
from app import create_app, db
from app.models import User

class TestLogin(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = self.app.test_client()

        with self.app.app_context():
            db.create_all()
            user = User(username='testuser')
            user.set_password('password')
            db.session.add(user)
            db.session.commit()

    def tearDown(self):
        with self.app.app_context():
            db.drop_all()

    def test_login_success(self):
        response = self.client.post('/', data=dict(
            username='testuser',
            password='password'
        ), follow_redirects=True)
        self.assertIn(b'Bienvenido', response.data)

    def test_login_failure(self):
        response = self.client.post('/', data=dict(
            username='testuser',
            password='wrongpass'
        ), follow_redirects=True)
        self.assertIn(b'Usuario o contrase', response.data)
