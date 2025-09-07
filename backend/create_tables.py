# create_tables.py
from app.database import Base, engine
from app import models

# This will create all tables defined in models.py
Base.metadata.create_all(bind=engine)

print("✅ Tables created successfully!")
