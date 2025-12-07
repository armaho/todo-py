import sys

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from todo.config import get_env, NotConfiguredError
from todo.persistence.alchemy import metadata, AlchemyUnitOfWork


db_url: str
try:
    db_url = get_env("DB_URL")
except NotConfiguredError as nce:
    print(f"error: {nce}")
    sys.exit(1)


engine = create_engine(db_url, echo=True)
metadata.create_all(engine)
session_factory = sessionmaker(bind=engine)

def get_uow():
    return AlchemyUnitOfWork(session_factory)
