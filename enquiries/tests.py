from django.test import TestCase
from django.urls import reverse

from .models import Enquiry


class EnquiryTests(TestCase):
    """Verify enquiry form submission, validation, and database persistence."""

    def test_valid_enquiry_saves_to_database(self):
        response = self.client.post(
            reverse('enquiries:create'),
            {
                'full_name': 'Dr. Ananya Sen',
                'email': 'ananya.sen@example.com',
                'organization': 'City General Hospital',
                'subject': 'Product Availability',
                'message': 'Please share availability details for sterile injectables.',
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 1)
        enquiry = Enquiry.objects.first()
        self.assertEqual(enquiry.full_name, 'Dr. Ananya Sen')
        self.assertContains(response, 'Your enquiry has been recorded')

    def test_invalid_enquiry_inputs_show_errors_and_do_not_save(self):
        response = self.client.post(
            reverse('enquiries:create'),
            {
                'full_name': 'A',
                'email': 'not-an-email',
                'organization': '',
                'subject': '',
                'message': 'short',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)
        self.assertContains(response, 'at least 2 characters')
        self.assertContains(response, 'Enter a valid email address')
        self.assertContains(response, 'at least 10 characters')
