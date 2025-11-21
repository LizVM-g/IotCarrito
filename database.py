import mysql.connector
from mysql.connector import pooling
from config import Config

class Database:
    _pool = None

    @classmethod
    def init_pool(cls):
        if cls._pool is None:
            cls._pool = pooling.MySQLConnectionPool(
                pool_name=Config.POOL_NAME,
                pool_size=Config.POOL_SIZE,
                **Config.DB_CONFIG
            )

    @classmethod
    def get_connection(cls):
        if cls._pool is None:
            cls.init_pool()
        return cls._pool.get_connection()
