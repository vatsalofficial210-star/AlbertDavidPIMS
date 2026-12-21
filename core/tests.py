from django.apps import apps
from django.test import TestCase
from django.urls import reverse


class ProjectSetupTests(TestCase):
    """Verify project structure, app registration, public routes, and responsive base template."""

    def test_all_required_apps_registered(self):
        expected = {
            'core',
            'products',
            'services',
            'enquiries',
            'distributors',
            'customers',
            'administration',
        }
        installed = {cfg.name for cfg in apps.get_app_configs()}
        self.assertTrue(expected.issubset(installed))

    def test_public_pages_return_200_and_use_base_template(self):
        routes = [
            ('core:home', 'Albert David Pharmaceutical Information Management System'),
            ('core:about', 'About Albert David PIMS'),
            ('products:list', 'Pharmaceutical Products'),
            ('services:list', 'Pharmaceutical Services'),
            ('enquiries:create', 'Submit an Enquiry'),
            ('distributors:index', 'Distributors'),
            ('customers:index', 'Customers'),
        ]
        for url_name, expected_heading in routes:
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, expected_heading)
                self.assertContains(response, 'name="viewport"')
                self.assertContains(response, 'css/main.css')
                self.assertContains(response, 'js/main.js')
                self.assertContains(response, 'class="nav-toggle"')
