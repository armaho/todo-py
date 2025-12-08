import sys

from datetime import datetime
from fastapi import FastAPI, HTTPException, Form
from todo.config.env import get_env
from todo.config.not_configured_error import NotConfiguredError
from todo.persistence.uow import get_uow
from todo.service.project import insert_project
from todo.service.project.project_service import delete_project, get_all_projects, get_project, update_project
from todo.service.task.task_service import delete_task, insert_task, update_task
from todo.persistence.model.task import TaskStatus
from todo.validation.invalid_entity_error import InvalidEntityError

app = FastAPI()


@app.post("/projects")
def add_project(name: str = Form(...), description: str = Form(...)):
    try:
        with get_uow() as uow:
            p = insert_project(name, description, uow)
            uow.commit()
            return {"id": p.id, "name": p.name, "description": p.description}
    except InvalidEntityError as iee:
        raise HTTPException(status_code=400, detail=str(iee))


@app.post("/tasks")
def add_task(project_id: int = Form(...), name: str = Form(...), description: str = Form(...), deadline: str = Form()):
    try:
        deadline_dt = datetime.strptime(deadline, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD.")

    try:
        with get_uow() as uow:
            t = insert_task(name, description, deadline_dt, project_id, uow)
            uow.commit()
            return {"id": t.id, "name": t.name, "description": t.description, "deadline": str(t.deadline)}
    except InvalidEntityError as iee:
        raise HTTPException(status_code=400, detail=str(iee))

@app.get("/projects/{project_id}")
def view_project(project_id: int):
    with get_uow() as uow:
        p = get_project(project_id, uow)
        return {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "tasks": [
                {
                    "id": t.id,
                    "name": t.name,
                    "description": t.description,
                    "status": t.status.value,
                    "deadline": str(t.deadline),
                }
                for t in p.tasks
            ],
        }


@app.get("/projects")
def view_all_projects():
    with get_uow() as uow:
        projects = get_all_projects(uow)
        return [
            {"id": p.id, "name": p.name, "description": p.description}
            for p in projects
        ]


@app.delete("/projects/{project_id}")
def delete_project_by_id(project_id: int):
    with get_uow() as uow:
        delete_project(project_id, uow)
        return {"status": "deleted"}


@app.delete("/tasks/{task_id}")
def delete_task_by_id(task_id: int):
    with get_uow() as uow:
        delete_task(task_id, uow)
        return {"status": "deleted"}


@app.put("/projects/{project_id}")
def update_project_by_id(project_id: int, name: str = Form(...), description: str = Form(...)):
    with get_uow() as uow:
        update_project(project_id, {"name": name, "description": description}, uow)
        return {"status": "updated"}


@app.put("/tasks/{task_id}/status")
def update_task_status(task_id: int, status: str = Form(...)):
    try:
        task_status = TaskStatus(status)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid status. Use todo, doing, done.")

    with get_uow() as uow:
        update_task(task_id, {"status": task_status}, uow)
        return {"status": "updated"}


@app.put("/tasks/{task_id}")
def update_task_properties(task_id: int, name: str = Form(...), description: str = Form(...), deadline: str = Form(...)):
    try:
        deadline_dt = datetime.strptime(deadline, "%Y-%m-%d").date()
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid date format. Use YYYY-MM-DD.")

    with get_uow() as uow:
        update_task(task_id, {"name": name, "description": description, "deadline": deadline_dt}, uow)
        return {"status": "updated"}


def start_server():
    port : int
    try:
        port = int(get_env("SERVER_PORT"))
    except NotConfiguredError as nce:
        print("error: {nce}")
        sys.exit(1)
    except ValueError as ve:
        print("error: invalid SERVER_PORT")
        sys.exit(1)

    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")

