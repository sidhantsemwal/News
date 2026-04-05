import datetime
import hashlib
import logging
import ssl
from email.utils import parsedate_to_datetime

import feedparser
from pydantic import HttpUrl

from RedisClient import RedisClient
from event import Event


class Producer:
    def __init__(self):
        self.redis_client = RedisClient()

    @staticmethod
    def parse_date(date_str: str) -> datetime.datetime | None:
        if not date_str:
            return None
        try:
            return parsedate_to_datetime(date_str)
        except Exception as e:
            try:
                return datetime.datetime.fromisoformat(date_str)
            except Exception as e:
                return None

    @staticmethod
    def generate_hash(url: HttpUrl):
        return hashlib.sha256(str(url).encode('utf-8')).hexdigest()

    @staticmethod
    def build_event(article:dict, source) -> Event:
        event = Event(
            id= Producer.generate_hash(article.get('link')),
            title=article.get('title'),
            url=article.get('link'),
            published_at=Producer.parse_date(article.get('published')),
            summary=article.get('summary'),
            source=source
        )
        return event


    def push_events_to_redis(self,sources: dict):
        ssl._create_default_https_context = ssl._create_unverified_context
        for source,source_rss_link in sources.items():
            try:
                feed = dict(feedparser.parse(source_rss_link))
                for article in feed['entries']:
                    event= self.build_event(article,source)
                    self.redis_client.enqueue(event)
            except Exception as e:
                logging.error(f"Error occured in {source} : {e}")


