from sqlalchemy import Column, Integer, String, Boolean

from app.database.database import Base


class Engineer(Base):
    __tablename__ = "engineers"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(String, unique=True)

    name = Column(String)

    email = Column(String)

    designation = Column(String)

    is_senior = Column(Boolean, default=False)

    general_shift = Column(Boolean, default=False)

    can_work_night = Column(Boolean, default=True)

    active = Column(Boolean, default=True)