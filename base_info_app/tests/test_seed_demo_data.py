from io import StringIO

from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase

from offers_app.models import Offer, OfferDetail
from orders_app.models import Order
from reviews_app.models import Review


class SeedDemoDataTests(TestCase):
    """The seed_demo_data command fills the live demo."""

    def run_command(self):
        call_command("seed_demo_data", stdout=StringIO())

    def test_creates_demo_content(self):
        self.run_command()
        self.assertEqual(Offer.objects.count(), 4)
        self.assertEqual(OfferDetail.objects.count(), 12)
        self.assertEqual(Order.objects.count(), 4)
        self.assertEqual(Review.objects.count(), 5)

    def test_running_twice_creates_nothing_new(self):
        self.run_command()
        self.run_command()
        self.assertEqual(Offer.objects.count(), 4)
        self.assertEqual(Review.objects.count(), 5)

    def test_demo_accounts_cannot_log_in(self):
        self.run_command()
        self.assertFalse(
            User.objects.get(username="sara_design").has_usable_password())
