from airbnb_app.db.models import *
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.user_name,
                   UserProfile.email,
                   UserProfile.phone_number,
                   UserProfile.role,
                   UserProfile.password
                   ]

class PropertyAdmin(ModelView, model=Property):
    column_list = [Property.title,
                   Property.description,
                   Property.price_per_night,
                   Property.city,
                   Property.property_type,
                   Property.rules,
                   Property.max_guests,
                   Property.is_active,
                   Property.owner_id
                   ]


class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.check_in,
                   Booking.check_out,
                   Booking.status,
                   Booking.property_id,
                   Booking.guest_id,
                   ]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.rating,
                   Review.comment,
                   Review.property_id,
                   Review.guest_id,
                   Review.created_date,
                   ]