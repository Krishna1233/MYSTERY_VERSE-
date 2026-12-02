from core.notification_engine import NotificationEngine


def test_notification_engine():

    engine = NotificationEngine()

    item = engine.add_notification(
        "CASE-01",
        "New evidence discovered."
    )

    assert item["read"] is False

    assert engine.get_unread_count("CASE-01") == 1

    assert engine.mark_as_read(
        "CASE-01",
        item["notification_id"]
    ) is True

    assert engine.get_unread_count("CASE-01") == 0

    assert engine.get_notification_summary(
        "CASE-01"
    )["total"] == 1

    print("NOTIFICATION ENGINE TEST PASSED")