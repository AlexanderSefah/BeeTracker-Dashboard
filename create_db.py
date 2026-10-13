from database import Base, engine
import models

print("Creating local bee monitoring database...")

Base.metadata.create_all(bind=engine)

print("Database created successfully.")