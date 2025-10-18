
from sqlalchemy.orm import Session

from DataValidation import TaskCreate, TaskResponse, TaskUpdate
from Database.DB import SessionLocal, Task, Base, engine
from Logging.MainLog import MLLogger
from fastapi import FastAPI
from fastapi import Depends, HTTPException, status



# Create tables automatically on startup
Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


get_db()


logger = MLLogger(name="TaskAPI", log_dir="logs")

app = FastAPI(title="Task Management API", version="1.0.0")
logger.info("FastAPI application initialized")


@app.post("/tasks/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    try:
        logger.info(f"Creating new task: {task.title}")

        db_task = Task(
            title=task.title,
            description=task.description,
            completed=task.completed
        )

        db.add(db_task)
        db.commit()
        db.refresh(db_task)

        logger.info(f"Task created successfully with ID: {db_task.id}")
        return db_task

    except Exception as e:
        logger.exception("Failed to create task")
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to create task")




from typing import List

@app.get("/tasks/", response_model=List[TaskResponse])
def get_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    try:
        logger.info(f"Fetching tasks with skip={skip}, limit={limit}")
        tasks = db.query(Task).offset(skip).limit(limit).all()
        logger.info(f"Retrieved {len(tasks)} tasks")
        return tasks
    except Exception as e:
        logger.exception("Failed to retrieve tasks")
        raise HTTPException(status_code=500, detail="Failed to retrieve tasks")


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    try:
        logger.info(f"Fetching task with ID: {task_id}")
        task = db.query(Task).filter(Task.id == task_id).first()

        if not task:
            logger.warning(f"Task with ID {task_id} not found")
            raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")

        logger.info(f"Task {task_id} retrieved successfully")
        return task
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Failed to retrieve task {task_id}")
        raise HTTPException(status_code=500, detail="Failed to retrieve task")




@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_update: TaskUpdate, db: Session = Depends(get_db)):
    try:
        logger.info(f"Updating task with ID: {task_id}")

        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            logger.warning(f"Task with ID {task_id} not found")
            raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")

        update_data = task_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(task, key, value)

        db.commit()
        db.refresh(task)

        logger.info(f"Task {task_id} updated successfully")
        return task
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Failed to update task {task_id}")
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to update task")


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    try:
        logger.info(f"Deleting task with ID: {task_id}")

        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            logger.warning(f"Task with ID {task_id} not found")
            raise HTTPException(status_code=404, detail=f"Task with ID {task_id} not found")

        db.delete(task)
        db.commit()

        logger.info(f"Task {task_id} deleted successfully")
        return None
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"Failed to delete task {task_id}")
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to delete task")