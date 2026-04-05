from RedisClient import RedisClient
from event import Event


class Consumer:

    def __init__(self):
        self.redis_client = RedisClient()

    def pull_event(self)->Event | None:
        event = self.redis_client.pop()
        return event

    def process_event(self,event:Event):
        #write to database
