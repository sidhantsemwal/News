import asyncio

from sqlalchemy.ext.asyncio import create_async_engine

from DatabaseConfig import DatabaseConfig


class DatabaseConnection:
    __instance = None
    _lock = asyncio.Lock()

    def __init__(self,config:DatabaseConfig):
        if DatabaseConnection.__instance is not None:
            raise Exception("This class is a singleton! Use only one instance! Already has been created.. Use get_instance()")

        self.config = config
        self.engine= create_async_engine(
            self.config.get_async_url(),
            echo = False,
            pool_size = 10,
            max_overflow = 20
        )
        self.session_factory =

    def connect(self):
        try:
            connection=

