import unittest
from app import create_app, db
from app.models import User

class TestUserModel(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.app_context().push()
        db.create_all()

    def tearDown(self):
        db.drop_all()

    def test_password_hashing(self):
        u = User(username='user1')
        u.set_password('mypassword')
        self.assertTrue(u.check_password('mypassword'))
        self.assertFalse(u.check_password('wrongpassword'))
