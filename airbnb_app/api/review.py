from fastapi import HTTPException, Depends, APIRouter
from airbnb_app.db.models import Review
from airbnb_app.db.schema import ReviewSchema
from airbnb_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from typing import List


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

review_router = APIRouter(
    prefix='/review',
    tags=['Review']
)


@review_router.post('/create/', response_model=ReviewSchema)
async def create_review(review: ReviewSchema, db: Session = Depends(get_db)):
    review_db = Review(
        rating=review.rating,
        comment=review.comment,
        created_date=review.created_date,
        guest_id=review.guest_id,
        property_id=review.property_id,
    )
    db.add(review_db)
    db.commit()
    db.refresh(review_db)
    return review_db



@review_router.get('/list/', response_model=List[ReviewSchema])
async def last_review(db: Session = Depends(get_db)):
   return db.query(Review).all()
