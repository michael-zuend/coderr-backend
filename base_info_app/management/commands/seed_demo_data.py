from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from base_info_app.management import demo_data
from offers_app.models import Offer, OfferDetail
from orders_app.models import Order
from profile_app.models import Profile
from reviews_app.models import Review

OFFER_TYPES = ["basic", "standard", "premium"]


class Command(BaseCommand):
    """Fill the platform with demo offers, orders and reviews.

    Safe to run more than once: existing entries are not created twice.
    The extra demo accounts get no usable password, so only the guest
    accounts (andrey, kevin) can log in.
    """

    help = "Create demo data for the live demo."

    def handle(self, *args, **options):
        users = {
            name: self.create_user(name, data)
            for name, data in demo_data.USERS.items()
        }
        offers = [self.create_offer(users, entry)
                  for entry in demo_data.OFFERS]
        for entry in demo_data.ORDERS:
            self.create_order(users, offers, entry)
        for entry in demo_data.REVIEWS:
            self.create_review(users, entry)
        self.stdout.write("Demo data is ready.")

    def create_user(self, name, data):
        """Create a user with profile, or update the existing one."""
        first, last, kind, location, description, hours = data
        user, created = User.objects.get_or_create(
            username=name, defaults={"email": f"{name}@demo.coderr"})
        if created:
            user.set_unusable_password()
        user.first_name, user.last_name = first, last
        user.save()
        profile, _ = Profile.objects.get_or_create(
            user=user, defaults={"type": kind})
        if kind == "business":
            profile.location = location
            profile.description = description
            profile.working_hours = hours
            profile.save()
        return user

    def create_offer(self, users, entry):
        """Create an offer with its three detail packages."""
        owner, title, description, details = entry
        offer, created = Offer.objects.get_or_create(
            user=users[owner], title=title,
            defaults={"description": description})
        if created:
            for detail, kind in zip(details, OFFER_TYPES):
                self.create_detail(offer, detail, kind)
        return offer

    def create_detail(self, offer, detail, kind):
        """Create one package (basic, standard or premium) of an offer."""
        title, revisions, days, price, features = detail
        OfferDetail.objects.create(
            offer=offer, title=title, revisions=revisions,
            delivery_time_in_days=days, price=price,
            features=features, offer_type=kind)

    def create_order(self, users, offers, entry):
        """Create an order as a copy of one offer package."""
        customer, business, index, kind, status = entry
        detail = offers[index].details.get(offer_type=kind)
        Order.objects.get_or_create(
            customer_user=users[customer], business_user=users[business],
            title=detail.title,
            defaults={
                "revisions": detail.revisions,
                "delivery_time_in_days": detail.delivery_time_in_days,
                "price": detail.price, "features": detail.features,
                "offer_type": kind, "status": status,
            })

    def create_review(self, users, entry):
        """Create one review from a customer for a business user."""
        reviewer, business, rating, text = entry
        Review.objects.get_or_create(
            reviewer=users[reviewer], business_user=users[business],
            defaults={"rating": rating, "description": text})
