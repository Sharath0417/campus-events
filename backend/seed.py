# seed.py
from app import models
from app.database import engine, SessionLocal
from sqlalchemy.exc import IntegrityError

def seed_admin():
    models.Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # adjust fields as per your models.Admin
        admin = models.Admin(name="admin", email="admin@example.com", password_hash="admin123")
        db.add(admin)
        db.commit()
    except IntegrityError:
        db.rollback()
    finally:
        db.close()
    print("Admin seeded or already exists")

if __name__ == "__main__":
    seed_admin()
