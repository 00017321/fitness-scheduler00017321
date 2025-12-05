
from django.db import transaction
from .models import Booking

def try_book_session(user, session):
    with transaction.atomic():
        session = type(session).objects.select_for_update().get(pk=session.pk)
        if session.is_canceled or session.bookings.count() >= session.capacity:
            return None
        booking, created = Booking.objects.get_or_create(user=user, session=session)
        return booking if created else None
