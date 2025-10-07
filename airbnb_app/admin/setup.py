from .views import *
from fastapi import FastAPI
from sqladmin import Admin
from airbnb_app.db.database import engine

def setup_admin(store_app: FastAPI):
    admin = Admin(store_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(PropertyAdmin)
    admin.add_view(BookingAdmin)
    admin.add_view(ReviewAdmin)
