from sqlalchemy.orm import Session
from db.models import Teacher


def get_all_teachers(db: Session):
    return db.query(Teacher).all()


def increment_student(db: Session, club_id: int):
    teacher = db.query(Teacher).filter(Teacher.id == club_id).first()
    if not teacher:
        return None
    teacher.student_count += 1
    db.commit()
    db.refresh(teacher)
    return teacher


def transfer_student(db: Session, from_id: int, to_id: int):
    from_club = db.query(Teacher).filter(Teacher.id == from_id).first()
    to_club = db.query(Teacher).filter(Teacher.id == to_id).first()
    if not from_club or not to_club:
        return None
    if from_club.student_count == 0:
        return None

    from_club.student_count -= 1
    to_club.student_count += 1
    db.commit()
    db.refresh(from_club)
    db.refresh(to_club)
    return from_club, to_club
