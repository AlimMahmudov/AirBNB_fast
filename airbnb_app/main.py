from fastapi import FastAPI
from airbnb_app.api import auth, property, booking, review
from starlette.middleware.sessions import SessionMiddleware
from airbnb_app.admin.setup import setup_admin
from airbnb_app.config import SECRET_KEY

airbnb_app = FastAPI()
airbnb_app.include_router(auth.auth_router)
airbnb_app.include_router(property.property_router)
airbnb_app.include_router(booking.booking_router)
airbnb_app.include_router(review.review_router)
airbnb_app.add_middleware(SessionMiddleware, secret_key=SECRET_KEY)
setup_admin(airbnb_app)
