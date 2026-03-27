from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class AuthFlowTests(APITestCase):
    def test_user_can_register_and_login(self):
        register_payload = {
            "email": "client@example.com",
            "password": "StrongPass123",
            "first_name": "Ali",
            "last_name": "Valiyev",
            "role": "customer",
            "preferred_language": "uz",
        }
        response = self.client.post(reverse("auth-register"), register_payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        login_response = self.client.post(
            reverse("token-obtain-pair"),
            {"email": "client@example.com", "password": "StrongPass123"},
            format="json",
        )
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn("access", login_response.data)
