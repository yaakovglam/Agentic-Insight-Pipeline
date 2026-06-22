# Architecture

## Event Flow

```mermaid
flowchart LR
    A[Simulated Feed] --> B[Kafka: raw.events]
    B --> C[Cleaner Service]
    C --> D[Kafka: clean.events]
    D --> E[LangGraph Agent Workflow]
    E --> F[Kafka: analyzed.insights]
    F --> G[Qdrant Vector DB]
    F --> H[n8n Webhook]
    H --> I[Slack or Email Alert]
```

## Agent Workflow

```mermaid
flowchart TD
    A[Clean Event] --> B[Classifier Agent]
    B --> C[Research and Verification Agent]
    C --> D[Executive Strategy Agent]
    D --> E[Final Insight]
```

## Topic Contracts

- `raw.events`: untrusted incoming business/social/news signal.
- `clean.events`: normalized event ready for analysis.
- `analyzed.insights`: final insight ready for vector storage and alerting.
