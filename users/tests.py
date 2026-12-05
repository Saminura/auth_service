from django.urls import reverse
from rest_framework.test import APITestCase


class AuthFlowTests(APITestCase):
    def test_full_flow(self):
        data = {"email": "a@b.com", "password": "StrongPass123!",
                "password_confirm": "StrongPass123!"}
        r = self.client.post(reverse("register"), data)
        self.assertEqual(r.status_code, 201)

        r = self.client.post(reverse("login"), {"email": "a@b.com", "password": "StrongPass123!"})
        self.assertEqual(r.status_code, 200)
        access, refresh = r.data["access"], r.data["refresh"]

        r = self.client.post(reverse("refresh"), {"refresh": refresh})
        self.assertEqual(r.status_code, 200)
        new_refresh = r.data["refresh"]

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access}")
        r = self.client.post(reverse("logout"), {"refresh": new_refresh})
        self.assertEqual(r.status_code, 205)

        r = self.client.post(reverse("refresh"), {"refresh": new_refresh})
        self.assertEqual(r.status_code, 401)
