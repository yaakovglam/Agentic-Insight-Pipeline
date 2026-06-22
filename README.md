# Agentic Insight Pipeline

Multi-Agent Corporate Brain: a real-time corporate intelligence pipeline that ingests business signals, cleans them, analyzes them with an agent workflow, stores long-term memory in a vector database, and triggers operational alerts.

## MVP Architecture

```text
Simulated Feed
  -> Kafka topic: raw.events
  -> Cleaner service
  -> Kafka topic: clean.events
  -> LangGraph agent workflow
  -> Kafka topic: analyzed.insights
  -> Qdrant vector database
  -> n8n webhook
  -> Slack/email alert
```

The first implementation stage intentionally uses an async Python pipeline instead of Spark. Spark can be added later once the core flow is working end to end.

## Services

- Kafka: event streaming backbone.
- Qdrant: vector database for long-term memory and similarity search.
- n8n: alert automation layer.
- Python services: producer, cleaner, agent workflow, storage, and alerting.

## Local Setup

Copy the environment template:

```bash
cp .env.example .env
```

Start the infrastructure:

```bash
docker compose up -d
```

Useful local URLs:

- Qdrant REST API: http://localhost:6333
- n8n: http://localhost:5678
- Kafka bootstrap from host: `localhost:9094`
- Kafka bootstrap from Docker network: `kafka:9092`

## Kafka Topics

The compose setup creates these topics automatically:

- `raw.events`
- `clean.events`
- `analyzed.insights`

## Current Stage

Stage 1 is the project scaffold and infrastructure foundation.

Next stages:

1. Build a simulated producer that writes raw business events to Kafka.
2. Build a cleaner service that normalizes text and writes clean events.
3. Add a deterministic no-LLM analyzer to prove the full pipeline.
4. Replace the analyzer with a LangGraph workflow:
   - Classifier Agent
   - Research & Verification Agent
   - Executive Strategy Agent
5. Persist insights in Qdrant.
6. Trigger n8n alerts for critical events.
