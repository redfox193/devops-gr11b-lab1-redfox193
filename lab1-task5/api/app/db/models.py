from sqlalchemy import Column, Integer, String
from db.database import Base

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    leader_name = Column(String, nullable=False)
    club_name = Column(String, nullable=False)
    student_count = Column(Integer, nullable=False, default=0)
