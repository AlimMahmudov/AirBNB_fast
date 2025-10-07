from .database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, Enum, DateTime, Text, Boolean
from datetime import datetime
from typing import Optional, List
from enum import Enum as PyEnum
from passlib.hash import bcrypt


class RoleChoices(str, PyEnum):
    guest = 'guest'
    host = 'host'


class ChoicesPropertyType(str, PyEnum):
    apartment = 'apartment'
    house = 'house'
    studio = 'studio'


class RoleChoicesProperty(str, PyEnum):
    no_smoking = 'no_smoking'
    pets_allowed = 'pets_allowed'


class ChoicesStatus(str, PyEnum):
    pending = 'pending'
    approved = 'approved'
    rejected = 'rejected'
    cancelled = 'cancelled'



class UserProfile(Base):
    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_name: Mapped[str] = mapped_column(String(32), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.guest)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    avatar: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


    user_property: Mapped[List['Property']] = relationship('Property', back_populates='owner',
                                                           cascade='all, delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship('RefreshToken', back_populates='user',
                                                            cascade='all, delete-orphan')
    user_booking: Mapped[List['Booking']] = relationship('Booking', back_populates='guest',
                                                         cascade='all, delete-orphan')
    user_review: Mapped[List['Review']] = relationship('Review', back_populates='guest', cascade='all, delete-orphan')

    def set_passwords(self, password: str):
        self.password = bcrypt.hash(password)


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_token')
    token: Mapped[str] = mapped_column(String(512), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Property(Base):
    __tablename__ = 'property'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(64))
    description: Mapped[str] = mapped_column(Text)
    price_per_night: Mapped[int] = mapped_column(Integer)
    city: Mapped[str] = mapped_column(String)
    address: Mapped[str] = mapped_column()
    property_type: Mapped[ChoicesPropertyType] = mapped_column(Enum(ChoicesPropertyType), default=ChoicesPropertyType.house)
    rules: Mapped[RoleChoicesProperty] = mapped_column(Enum(RoleChoicesProperty), default=RoleChoicesProperty.no_smoking)
    max_guests: Mapped[int] = mapped_column(Integer, default=4)
    is_active: Mapped[bool] = mapped_column(Boolean, default=False)

    owner_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    owner: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_property')

    property_images: Mapped[List['PropertyImage']] = relationship('PropertyImage', back_populates='property',
                                                                  cascade='all, delete-orphan')
    property_booking: Mapped[List['Booking']] = relationship('Booking', back_populates='property',
                                                             cascade='all, delete-orphan')
    property_review: Mapped[List['Review']] = relationship('Review', back_populates='property',
                                                           cascade='all, delete-orphan')


class PropertyImage(Base):
    __tablename__ = 'property_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    images: Mapped[str] = mapped_column(String, nullable=True)
    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property: Mapped[Property] = relationship(Property, back_populates='property_images')


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    check_in: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    check_out: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[ChoicesStatus] = mapped_column(Enum(ChoicesStatus), default=ChoicesStatus.pending)

    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property: Mapped[Property] = relationship(Property, back_populates='property_booking')

    guest_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    guest: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_booking')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    rating: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    comment: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property: Mapped[Property] = relationship(Property, back_populates='property_review')

    guest_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    guest: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_review')