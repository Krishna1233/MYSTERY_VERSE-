
from datetime import datetime, timezone


class NotificationEngine:

    def __init__(self):
        self.notifications = {}

    def add_notification(
        self, case_id, message, category="General"
    ):
        if not all([case_id, message]):
            raise ValueError("Case ID and message are required.")

        if case_id not in self.notifications:
            self.notifications[case_id] = []

        notification = {
            "notification_id": len(
                self.notifications[case_id]
            ) + 1,
            "message": message,
            "category": category,
            "created_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "read": False
        }

        self.notifications[case_id].append(notification)
        return notification.copy()

    def get_notifications(self, case_id):
        return [
            item.copy()
            for item in self.notifications.get(case_id, [])
        ]

    def mark_as_read(self, case_id, notification_id):
        for item in self.notifications.get(case_id, []):
            if item["notification_id"] == notification_id:
                item["read"] = True
                return True

        return False

    def get_unread_count(self, case_id):
        return sum(
            1 for item in self.notifications.get(case_id, [])
            if not item["read"]
        )

    def clear_notifications(self, case_id):
        if case_id not in self.notifications:
            return False

        del self.notifications[case_id]
        return True
