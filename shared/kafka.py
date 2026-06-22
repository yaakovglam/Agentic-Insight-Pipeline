import json
from collections.abc import AsyncIterator
from typing import TypeVar

from aiokafka import AIOKafkaConsumer, AIOKafkaProducer
from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


def encode_model(model: BaseModel) -> bytes:
    return model.model_dump_json().encode("utf-8")


def decode_json(raw: bytes) -> dict:
    return json.loads(raw.decode("utf-8"))


async def create_producer(bootstrap_servers: str) -> AIOKafkaProducer:
    producer = AIOKafkaProducer(bootstrap_servers=bootstrap_servers)
    await producer.start()
    return producer


async def consume_json(
    topic: str,
    bootstrap_servers: str,
    group_id: str,
) -> AsyncIterator[dict]:
    consumer = AIOKafkaConsumer(
        topic,
        bootstrap_servers=bootstrap_servers,
        group_id=group_id,
        auto_offset_reset="earliest",
        enable_auto_commit=True,
    )
    await consumer.start()
    try:
        async for message in consumer:
            yield decode_json(message.value)
    finally:
        await consumer.stop()
