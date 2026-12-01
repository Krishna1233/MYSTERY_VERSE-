
from copy import deepcopy
from datetime import datetime, timezone


class NotificationEngine:

    def __init__(self):
        self.notifications = {}
        self._next_notification_id = {}

    def add_notification(
        self, case_id, message, category="General"
    ):

        for name, value in {
            "case_id": case_id,
            "message": message,
            "category": category
        }.items():

            if not isinstance(value, str) or not value.strip():
                raise ValueError(
                    f"{name} must be a non-empty string."
                )

        case_id = case_id.strip()
        message = message.strip()
        category = category.strip()

        if case_id not in self.notifications:
            self.notifications[case_id] = []
            self._next_notification_id[case_id] = 1

        notification = {
            "notification_id": self._next_notification_id[case_id],
            "message": message,
            "category": category,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "read": False,
            "read_at": None
        }

        self._next_notification_id[case_id] += 1
        self.notifications[case_id].append(notification)

        return deepcopy(notification)

    def get_notifications(self, case_id):

        return deepcopy(
            self.notifications.get(case_id, [])
        )

    def mark_as_read(self, case_id, notification_id):

        for item in self.notifications.get(case_id, []):

            if item["notification_id"] == notification_id:

                if not item["read"]:
                    item["read"] = True
                    item["read_at"] = (
                        datetime.now(timezone.utc).isoformat()
                    )

                return True

        return False

    def get_unread_count(self, case_id):

        return sum(
            1 for item in self.notifications.get(case_id, [])
            if not item["read"]
        )

    def get_read_notifications(self, case_id):

        return [
            item for item in self.get_notifications(case_id)
            if item["read"]
        ]

    def get_unread_notifications(self, case_id):

        return [
            item for item in self.get_notifications(case_id)
            if not item["read"]
        ]

    def mark_all_as_read(self, case_id):

        notifications = self.notifications.get(case_id)

        if notifications is None:
            return 0

        current_time = datetime.now(timezone.utc).isoformat()
        updated = 0

        for item in notifications:

            if not item["read"]:
                item["read"] = True
                item["read_at"] = current_time
                updated += 1

        return updated

    def get_notifications_by_category(
        self, case_id, category
    ):

        if not isinstance(category, str):
            return []

        return [
            item for item in self.get_notifications(case_id)
            if item["category"].casefold()
            == category.strip().casefold()
        ]

    def get_notification(
        self, case_id, notification_id
    ):

        for item in self.notifications.get(case_id, []):

            if item["notification_id"] == notification_id:
                return deepcopy(item)

        return None

    def remove_notification(
        self, case_id, notification_id
    ):

        items = self.notifications.get(case_id)

        if items is None:
            return False

        for index, item in enumerate(items):

            if item["notification_id"] == notification_id:
                del items[index]

                if not items:
                    del self.notifications[case_id]
                    self._next_notification_id.pop(case_id, None)

                return True

        return False

    def clear_notifications(self, case_id):

        if case_id not in self.notifications:
            return False

        del self.notifications[case_id]
        self._next_notification_id.pop(case_id, None)

        return True

    def get_notification_summary(self, case_id):

        items = self.get_notifications(case_id)

        unread = sum(
            1 for item in items if not item["read"]
        )

        return {
            "total": len(items),
            "read": len(items) - unread,
            "unread": unread
        }
