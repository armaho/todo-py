from sqlalchemy import DateTime, ForeignKey, MetaData, Table, Column, String, Integer
import sqlalchemy
from sqlalchemy.orm import registry, relationship

from todo.persistence.model import Project, Task, TaskStatus
from todo.persistence.model import project, task


metadata = MetaData()

mapper_registry = registry()

projects = Table(
        'projects', metadata,
        Column("id", Integer, primary_key=True, autoincrement=True),
        Column("name", String(project.MAX_NAME_LEN), nullable=False),
        Column("description", String(project.MAX_DESCRIPTION_LEN), nullable=False))

mapper_registry.map_imperatively(
    Project,
    projects,
    properties={
        "tasks": relationship(Task, 
                              back_populates="project", 
                              cascade="all, delete-orphan")
    },
)

tasks = Table(
        "tasks",
        metadata,
        Column("id", Integer, primary_key=True, autoincrement=True),
        Column("name", String(task.MAX_NAME_LEN), nullable=False),
        Column("description", String(task.MAX_DESCRIPTION_LEN), nullable=True),
        Column("status", sqlalchemy.Enum(TaskStatus), 
               nullable=False, default=TaskStatus.TODO),
        Column("deadline", DateTime, nullable=True),
        Column("closed_at", DateTime, nullable=True),
        Column("project_id", Integer, ForeignKey("projects.id"), nullable=False))

mapper_registry.map_imperatively(
    Task,
    tasks,
    properties={
        "project": relationship(Project, back_populates="tasks")
    },
)
