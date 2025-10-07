from fastapi import HTTPException, Depends, APIRouter
from airbnb_app.db.models import Booking
from airbnb_app.db.schema import BookingSchema
from airbnb_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

booking_router = APIRouter(
    prefix='/booking',
    tags=['Booking']
)


@booking_router.post('/create/', response_model=BookingSchema)
async def create_booking(booking: BookingSchema, db: Session = Depends(get_db)):
    booking_db = Booking(
        check_in=booking.check_in,
        check_out=booking.check_out,
        status=booking.status,
        property_id = booking.property_id,
        guest_id = booking.guest_id

    )
    db.add(booking_db)
    db.commit()
    db.refresh(booking_db)
    return booking_db



@booking_router.get('/list/', response_model=List[BookingSchema])
async def last_booking(db: Session = Depends(get_db)):
   return db.query(Booking).all()


@booking_router.get('/{booking_id}/')
async def detail_booking(booking_id: int, db: Session = Depends(get_db)):
   booking_db =  db.query(Booking).filter(Booking.id == booking_id).first()
   if booking_db is None:
       raise HTTPException(status_code=404, detail='booking not')
   return booking_db


@booking_router.put('/{booking_id}/', response_model=dict)
async def update_booking(booking: BookingSchema, booking_id: int,
                          db: Session = Depends(get_db)):
   booking_db =  db.query(Booking).filter(Booking.id == booking_id).first()
   if booking_db is None:
       raise HTTPException(status_code=404, detail='not a data')
   booking_db.status = booking.status
   db.add(booking_db)
   db.commit()
   db.refresh(booking_db)
   return {'message': 'Update'}


@booking_router.delete('/{booking_id}/')
async def delete_booking(booking_id: int, db: Session = Depends(get_db)):
   booking_db =  db.query(Booking).filter(Booking.id == booking_id).first()
   if booking_db is None:
       raise HTTPException(status_code=404, detail='booking not')
   db.delete(booking_db)
   db.commit()
   return {'message': 'Delete'}