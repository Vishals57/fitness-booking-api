from database import SessionLocal, engine
import models
from datetime import datetime

def seed():
    db = SessionLocal()
    # Create some initial classes
    classes = [
        models.FitnessClass(name="Yoga Flow", dateTime=datetime(2025, 6, 15, 10, 0), instructor="John Doe", availableSlots=20),
        models.FitnessClass(name="Zumba Dance", dateTime=datetime(2025, 6, 16, 18, 0), instructor="Sarah Khan", availableSlots=15),
        models.FitnessClass(name="HIIT Hardcore", dateTime=datetime(2025, 6, 17, 7, 0), instructor="Mike Ross", availableSlots=10)
    ]
    
    db.add_all(classes)
    db.commit()
    print("Database seeded with sample classes!")
    db.close()

if __name__ == "__main__":
    models.Base.metadata.create_all(bind=engine)
    seed()