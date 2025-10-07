from fastapi import HTTPException, Depends, APIRouter
from airbnb_app.db.models import Property
from airbnb_app.db.schema import PropertySchema
from airbnb_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

property_router = APIRouter(
    prefix='/property',
    tags=['Property']
)


@property_router.post('/create/', response_model=PropertySchema)
async def create_property(property: PropertySchema, db: Session = Depends(get_db)):
    property_db = Property(
        title=property.title,
        description=property.description,
        price_per_night=property.price_per_night,
        city=property.city,
        address=property.address,
        property_type=property.property_type,
        rules=property.rules,
        max_guests=property.max_guests,
        is_active=property.is_active,
        owner_id=property.owner_id
    )
    db.add(property_db)
    db.commit()
    db.refresh(property_db)
    return property_db



@property_router.get('/list/', response_model=List[PropertySchema])
async def last_property(db: Session = Depends(get_db)):
   return db.query(Property).all()


@property_router.get('/{property_id}/')
async def detail_property(property_id: int, db: Session = Depends(get_db)):
   property_db =  db.query(Property).filter(Property.id == property_id).first()
   if property_db is None:
       raise HTTPException(status_code=404, detail='not property')
   return property_db


@property_router.put('/{property_id}/', response_model=dict)
async def update_property(property: PropertySchema, property_id: int,
                          db: Session = Depends(get_db)):
   property_db =  db.query(Property).filter(Property.id == property_id).first()
   if property_db is None:
       raise HTTPException(status_code=404, detail='not a data')
   property_db.title = property.title
   db.add(property_db)
   db.commit()
   db.refresh(property_db)
   return {'message': 'Update'}


@property_router.delete('/{property_id}/')
async def delete_property(property_id: int, db: Session = Depends(get_db)):
   property_db =  db.query(Property).filter(Property.id == property_id).first()
   if property_db is None:
       raise HTTPException(status_code=404, detail='not property')
   db.delete(property_db)
   db.commit()
   return {'message': 'Delete'}