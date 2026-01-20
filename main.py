# Entry point

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List  # <--- Add this line
import models, schemas, auth, database
from datetime import datetime
import pytz

models.Base.metadata.create_all(bind=database.engine)
app = FastAPI(title="Fitness Studio Booking API")

IST = pytz.timezone('Asia/Kolkata')

# Dependency to protect routes
def get_current_user(token: str, db: Session = Depends(database.get_db)):
    try:
        payload = auth.jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
        email: str = payload.get("sub")
        user = db.query(models.User).filter(models.User.email == email).first()
        if user is None: raise HTTPException(status_code=401)
        return user
    except:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/signup")
def signup(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    hashed_pw = auth.hash_password(user.password)
    db_user = models.User(name=user.name, email=user.email, hashed_password=hashed_pw)
    db.add(db_user)
    db.commit()
    return {"message": "User created successfully"}

@app.post("/login")
def login(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if not db_user or not auth.verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    token = auth.create_access_token(data={"sub": db_user.email})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/classes")
def create_class(cls: schemas.ClassCreate, db: Session = Depends(database.get_db), current_user=Depends(get_current_user)):
    # Convert incoming time to IST
    ist_time = cls.dateTime.astimezone(IST).replace(tzinfo=None)
    db_class = models.FitnessClass(**cls.dict())
    db_class.dateTime = ist_time
    db.add(db_class)
    db.commit()
    return {"message": "Class created"}

@app.get("/classes", response_model=List[schemas.ClassOut])
def get_classes(db: Session = Depends(database.get_db)):
    return db.query(models.FitnessClass).all()

@app.post("/book")
def book_class(booking: schemas.BookingCreate, db: Session = Depends(database.get_db), current_user=Depends(get_current_user)):
    db_class = db.query(models.FitnessClass).filter(models.FitnessClass.id == booking.class_id).first()
    
    if not db_class:
        raise HTTPException(status_code=404, detail="Class not found")
    if db_class.availableSlots <= 0:
        raise HTTPException(status_code=400, detail="No slots available")

    # Transaction: Deduct slot and create booking
    db_class.availableSlots -= 1
    new_booking = models.Booking(
        user_id=current_user.id,
        class_id=booking.class_id,
        client_name=booking.client_name,
        client_email=booking.client_email
    )
    db.add(new_booking)
    db.commit()
    return {"message": "Booking successful"}

@app.get("/bookings")
def get_my_bookings(db: Session = Depends(database.get_db), current_user=Depends(get_current_user)):
    return db.query(models.Booking).filter(models.Booking.user_id == current_user.id).all()