from app.database.connection import Base, engine
from app.models.user import User
from app.models.profile import Profile

Base.metadata.create_all(bind=engine)