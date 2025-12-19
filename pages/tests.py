from django.test import TestCase
from django.test import simpleTestCase

class SimpleTest (simpleTestCase):
    def test_home_page_status_code(self):
        response=self.client.get('/')
        self.assertEqual(response.status_status_code, 200)

    def test_about_page_status_code(self):
        response=self.client.get('/about/')
        self.assertEqual(response.status_code, 200)

# Create your tests here.
