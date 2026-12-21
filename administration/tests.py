from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AdministrationAccessTests(TestCase):
    """Verify permission and access controls for the administration dashboard."""

    def setUp(self):
        self.regular_user = User.objects.create_user(
            username='customer1',
            password='SafePassword123!',
            is_staff=False,
        )
        self.staff_user = User.objects.create_user(
            username='staff1',
            password='SafePassword123!',
            is_staff=True,
        )

    def test_anonymous_user_redirected_to_login(self):
        dashboard_url = reverse('administration:dashboard')
        response = self.client.get(dashboard_url)
        self.assertRedirects(response, f"{reverse('administration:login')}?next={dashboard_url}")

    def test_non_staff_user_receives_403(self):
        self.client.login(username='customer1', password='SafePassword123!')
        response = self.client.get(reverse('administration:dashboard'))
        self.assertEqual(response.status_code, 403)

    def test_staff_user_can_access_dashboard(self):
        self.client.login(username='staff1', password='SafePassword123!')
        response = self.client.get(reverse('administration:dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Administration Dashboard')
