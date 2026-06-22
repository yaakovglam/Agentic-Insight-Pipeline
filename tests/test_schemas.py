from shared.schemas import AnalyzedInsight, RawEvent, Sentiment


def test_raw_event_has_generated_id() -> None:
    event = RawEvent(source="simulated_news", text="Acme faces product backlash")

    assert event.id.startswith("evt_")


def test_insight_defaults_are_safe() -> None:
    insight = AnalyzedInsight(event_id="evt_1", summary="No material risk found.")

    assert insight.sentiment == Sentiment.unknown
    assert insight.critical is False
