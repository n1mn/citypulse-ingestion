from sqlalchemy import select
from app.database.session import SessionLocal
from app.models.city import City
from fastapi import APIRouter

class CityService:
    """
    Handles retrieval of city information from the database.

    Encapsulates database queries related to cities and provides
    data required by the API layer.
    """
    def get_all_cities(self):
        session = SessionLocal()
        try:
            cities = session.scalars(
                select(City)
            ).all()
            return cities
        finally:
            session.close()

