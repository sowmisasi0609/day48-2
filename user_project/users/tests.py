
from rest_framework.test import APITestCase
from rest_framework import status
from .models import User

class UserRegistrationAPITestCase(APITestCase):

    def test_user_registration(self):
        data = {
            'username': 'testuser',
            'email': 'testuser@example.com',
            'password': 'password123'
        }
        response = self.client.post('/v1/users/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['username'], 'testuser')

    def test_get_users(self):
        User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='password123'
        )
        response = self.client.get('/v1/users/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
