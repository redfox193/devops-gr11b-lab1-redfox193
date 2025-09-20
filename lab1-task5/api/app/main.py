import uvicorn

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import SessionLocal, engine
from db import models, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/teachers")
def read_teachers(db: Session = Depends(get_db)):
    return crud.get_all_teachers(db)


@app.put("/join_club")
def join_club(club_id: int, db: Session = Depends(get_db)):
    teacher = crud.increment_student(db, club_id)
    if not teacher:
        raise HTTPException(status_code=404, detail="Club not found")
    return teacher


@app.put("/transfer")
def transfer_student(from_id: int, to_id: int, db: Session = Depends(get_db)):
    result = crud.transfer_student(db, from_id, to_id)
    if not result:
        raise HTTPException(status_code=404, detail="Invalid club ids or no students to transfer")
    from_club, to_club = result
    return {"from_club": from_club, "to_club": to_club}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)