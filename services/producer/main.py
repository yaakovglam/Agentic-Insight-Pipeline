from shared.config import get_settings
from shared.logging import configure_logging


def main() -> None:
    configure_logging()
    settings = get_settings()
    print(f"Producer scaffold ready. Kafka: {settings.kafka_bootstrap_servers}")


if __name__ == "__main__":
    main()
