from fastapi import FastAPI, HTTPException
app = FastAPI()

tasks = [
    { "id": 101,"title": "Learn Python", "completed": False},
    { "id": 102, "title": "Learn API", "completed": False },
    {"id": 103,"title": "Learn Lists","completed": True}
    ]

@app.get("/root")
def root():
    return {"message": "Task API is running"}

@app.get("/tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
        
    raise HTTPException(
        status_code=404,
        detail=f"Task with id {task_id} was not found"
    )