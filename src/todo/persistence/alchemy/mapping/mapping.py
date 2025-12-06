from sqlalchemy import MetaData, Table, Column, String, Integer
from sqlalchemy.orm import registry

from todo.persistence.model import Project


metadata = MetaData()

mapper_registry = registry()

projects = Table(
        'projects', metadata,
        Column("id", Integer, primary_key=True, autoincrement=True),
        Column("name", String(255), nullable=False),
        Column("description", String(500), nullable=False))

mapper_registry.map_imperatively(Project, projects)

