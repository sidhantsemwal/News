import redis

from Constants import Constants
from event import Event

class RedisClient:

    def __init__(self):
        self.client=redis.Redis(host=Constants.HOST_NAME.value, port=int(Constants.PORT.value), db=0, decode_responses=True)

    def enqueue(self,event: Event):
        if self.create_key(event.event_id):
            self.client.lpush(Constants.QUEUE.value, event.model_dump_json())

    def pop(self)->Event | None:
        data= self.client.brpop(Constants.QUEUE.value, timeout=10)
        if not data:
            return None
        event = Event.model_validate_json(data[1])
        return event

    def create_key(self, event_id:str)->bool:
        return self.client.set(f'{Constants.SET_PREFIX}{event_id}',1,ex=86400,nx=True)





