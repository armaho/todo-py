import sys

from datetime import datetime

from todo.cli import InvalidCommandException
from todo.persistence.model.task import TaskStatus
from todo.persistence.uow import get_uow
from todo.service.project import insert_project
from todo.service.project.project_service import delete_project, get_all_projects, get_project, update_project
from todo.service.task.task_service import delete_task, insert_task, update_task


def handle_add_project_command():
    name = input("name: ")
    desc = input("description: ")
    
    with get_uow() as uow:
        p = insert_project(name, desc, uow)
        uow.commit()
        print(f"project successfully added. id: {p.id}")


def handle_add_task_command():
    project_id = int(input("project id: "))
    name = input("name: ")
    desc = input("description: ")
    deadline = input("deadline (yyyy-mm-dd): ").strip()
    try:
        deadline = datetime.strptime(deadline, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")

    with get_uow() as uow:
        t = insert_task(name, desc, deadline, project_id, uow)
        uow.commit()
        print(f"task successfully added. id: {t.id}")


def handle_add_command():
    typ = input("[p]roject, [t]ask: ")

    match typ:
        case "p":
            handle_add_project_command()
        case "t":
            handle_add_task_command()
        case _:
            raise InvalidCommandException(typ)


def handle_view_project_by_id_command():
    _id = int(input("id: "))

    with get_uow() as uow:
        p = get_project(_id, uow)

        print(f"+ name: {p.name}")
        print(f"+ desc: {p.description}")
        print("+ tasks:")
        for t in p.tasks:
            print(f"\t- id: {t.id} - name: {t.name} - desc: {t.description} - status: {t.status} - deadline: {t.deadline}")


def handle_view_all_projects_command():
    with get_uow() as uow:
        projects = get_all_projects(uow)

        for p in projects:
            print(f"+ id: {p.id} - name: {p.name} - description: {p.description}")


def handle_view_project_command():
    typ = input("by [i]d, [a]ll: ")

    match typ:
        case "i":
            handle_view_project_by_id_command()
        case "a":
            handle_view_all_projects_command()
        case _:
            raise InvalidCommandException(typ)


def handle_view_command():
    typ = input("[p]roject: ")

    match typ:
        case "p":
            handle_view_project_command()
        case _:
            raise InvalidCommandException(typ)


def handle_exit_command():
    sys.exit(0)


def handle_delete_project_by_id_command():
    _id = int(input("id: "))

    with get_uow() as uow:
        delete_project(_id, uow)


def handle_delete_task_by_id_command():
    _id = int(input("id: "))

    with get_uow() as uow:
        delete_task(_id, uow)


def handle_delete_command():
    typ = input("[p]roject, [t]ask: ")

    match typ:
        case "p":
            handle_delete_project_by_id_command()
        case "t":
            handle_delete_task_by_id_command()
        case _:
            raise InvalidCommandException(typ)


def handle_update_project_by_id_command():
    _id = int(input("id: "))
    name = input("new name: ")
    desc = input("new desc: ")

    with get_uow() as uow:
        update_project(_id, {"name": name, "description": desc}, uow)


def handle_update_task_status_by_id_command():
    _id = int(input("id: "))
    status = input("status (todo, doing, done): ").strip().lower()

    with get_uow() as uow:
        update_task(_id, {"status": TaskStatus(status)}, uow)


def handle_update_task_properties_by_id_command():
    _id = int(input("id: "))
    name = input("new name: ")
    desc = input("new desc: ")
    deadline = input("new deadline (yyyy-mm-dd): ").strip()
    try:
        deadline = datetime.strptime(deadline, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")

    with get_uow() as uow:
        update_task(_id, 
                   {"name": name, "description": desc, "deadline": deadline},
                   uow)


def handle_update_task_by_id_command():
    typ = input("change [s]tatus, [o]ther: ")

    match typ:
        case "s":
            handle_update_task_status_by_id_command()
        case "o":
            handle_update_task_properties_by_id_command()
        case _:
            raise InvalidCommandException(typ)


def handle_update_command():
    typ = input("[p]roject, [t]ask: ")

    match typ:
        case "p":
            handle_update_project_by_id_command()
        case "t":
            handle_update_task_by_id_command()
        case _:
            raise InvalidCommandException(typ)


def handle_command():
    command = input("[a]dd, [u]pdate, [d]elete, [v]iew, [e]xit: ")

    match command:
        case "a":
            handle_add_command()
        case "u":
            handle_update_command()
        case "v":
            handle_view_command()
        case "e":
            handle_exit_command()
        case "d":
            handle_delete_command()
        case _:
            raise InvalidCommandException(command)


def start_console():
    print("welcome to this todo list")

    while True:
        try:
            handle_command()
        except Exception as e:
            print(e)

