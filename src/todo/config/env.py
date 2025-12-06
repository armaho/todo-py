from dotenv import load_dotenv
import os

from todo.config.not_configured_error import NotConfiguredError


load_dotenv()
        

def get_env(name: str) -> str:
    conf = os.getenv(name)
    if conf is None:
        raise NotConfiguredError(name)        

    return conf

