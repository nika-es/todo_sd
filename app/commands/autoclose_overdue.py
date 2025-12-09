from datetime import datetime
from app.db.session import SessionLocal
from app.models.task import Task

def autoclose():
    session = SessionLocal()

    overdue = session.query(Task).filter(
        Task.deadline < datetime.now(),
        Task.status != "done"
    ).all()

    for task in overdue:
        task.status = "done"

    session.commit()
    session.close()
