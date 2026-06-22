from shared.config import get_settings
from shared.logging import configure_logging


def main() -> None:
    configure_logging()
    settings = get_settings()
    print(f"Cleaner scaffold ready. Raw topic: {settings.kafka_raw_topic}")


if __name__ == "__main__":
    main()
