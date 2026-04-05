from enum import Enum
class Constants(Enum):
    QUEUE = 'news:queue'
    SET_PREFIX = 'news:dedup:'
    HOST_NAME = 'localhost'
    PORT = 6379
    MAX_RETRIES = 3
    RETRY_DELAY_IN_SECONDS = 3
    DATABASE_URL = "postgresql://postgres:password@localhost:5432/news_db"