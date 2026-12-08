# ============================================================
# MYSTERYVERSE - COMPLETE GAME INTEGRATION ENGINE
# Single-file backend integration for all 10 mystery levels
# ============================================================

from copy import deepcopy
from datetime import datetime, timezone
from threading import RLock
import uuid


class GameIntegration:

    VERSION = "1.0.0"

    def __init__(self, mystery_service=None):
        self.service = mystery_service
        self._lock = RLock()

        # Independent progress for every case
        self._cases = {}

        self._events = {}

    # --------------------------------------------------------
    # TIME
    # --------------------------------------------------------

    def _now(self):
        return datetime.now(timezone.utc).isoformat()

    # --------------------------------------------------------
    # SAFE VALUE
    # --------------------------------------------------------

    def _string(self, value):
        if value is None:
            return ""
        return str(value).strip()

    def _list(self, value):
        if isinstance(value, (list, tuple, set)):
            return list(value)
        return []

    # --------------------------------------------------------
    # CASE REGISTRATION
    # --------------------------------------------------------

    def register_case(self, case_data):
        if not isinstance(case_data, dict):
            raise ValueError("Case data must be a dictionary.")

        case_id = self._string(case_data.get("case_id"))

        if not case_id:
            raise ValueError("Case ID is required.")

        with self._lock:
            if case_id not in self._cases:
                self._cases[case_id] = {
                    "case_id": case_id,
                    "case_type": self._string(
                        case_data.get("case_type")
                    ),
                    "location": self._string(
                        case_data.get("location")
                    ),
                    "evidence": self._list(
                        case_data.get("evidence")
                    ),
                    "suspects": self._list(
                        case_data.get("suspects")
                    ),
                    "collected_evidence": [],
                    "interviewed_suspects": [],
                    "status": "In Progress",
                    "started_at": self._now(),
                    "completed_at": None,
                    "last_event_id": None,
                    "events": [],
                    "result": None,
                }

            return self.get_progress(case_id)

    # --------------------------------------------------------
    # GET CASE
    # --------------------------------------------------------

    def get_case(self, case_id):
        case_id = self._string(case_id)

        with self._lock:
            case = self._cases.get(case_id)

            if not case:
                return None

            return deepcopy(case)

    # --------------------------------------------------------
    # EVENT DUPLICATE PROTECTION
    # --------------------------------------------------------

    def _event_seen(self, case, event_id):
        if not event_id:
            return False

        return any(
            event.get("event_id") == event_id
            for event in case["events"]
        )

    def _record_event(self, case, event_type, event_id=None):
        event = {
            "event_id": event_id or str(uuid.uuid4()),
            "type": event_type,
            "timestamp": self._now(),
        }

        case["events"].append(event)

        # Keep memory under control
        case["events"] = case["events"][-500:]

        return event

    # --------------------------------------------------------
    # BACKEND EVIDENCE COLLECTION
    # --------------------------------------------------------

    def collect_evidence(
        self,
        case_id,
        evidence,
        event_id=None
    ):
        case_id = self._string(case_id)
        evidence = self._string(evidence)

        with self._lock:
            case = self._cases.get(case_id)

            if not case:
                return {
                    "success": False,
                    "message": "Case not registered."
                }

            if case["status"] != "In Progress":
                return {
                    "success": False,
                    "message": "Investigation is not active."
                }

            if self._event_seen(case, event_id):
                return {
                    "success": True,
                    "duplicate": True,
                    "message": "Event already processed."
                }

            if evidence not in [
                self._string(item)
                for item in case["evidence"]
            ]:
                return {
                    "success": False,
                    "message": "Invalid evidence."
                }

            if evidence in case["collected_evidence"]:
                return {
                    "success": True,
                    "duplicate": True,
                    "message": "Evidence already collected."
                }

            # Existing service integration
            if self.service is not None:
                try:
                    self.service.collect_evidence(
                        case_id,
                        evidence
                    )
                except Exception as exc:
                    return {
                        "success": False,
                        "message": "Existing service rejected evidence.",
                        "error": str(exc)
                    }

            case["collected_evidence"].append(evidence)

            self._record_event(
                case,
                "evidence_collected",
                event_id
            )

            return {
                "success": True,
                "message": "Evidence collected successfully.",
                "evidence": evidence,
                "progress": self.get_progress(case_id)
            }

    # --------------------------------------------------------
    # SUSPECT INTERVIEW
    # --------------------------------------------------------

    def interview_suspect(
        self,
        case_id,
        suspect,
        event_id=None
    ):
        case_id = self._string(case_id)
        suspect = self._string(suspect)

        with self._lock:
            case = self._cases.get(case_id)

            if not case:
                return {
                    "success": False,
                    "message": "Case not registered."
                }

            if case["status"] != "In Progress":
                return {
                    "success": False,
                    "message": "Investigation is not active."
                }

            if self._event_seen(case, event_id):
                return {
                    "success": True,
                    "duplicate": True,
                    "message": "Interview event already processed."
                }

            valid_suspects = []

            for item in case["suspects"]:
                if isinstance(item, dict):
                    valid_suspects.append(
                        self._string(item.get("name"))
                    )
                else:
                    valid_suspects.append(self._string(item))

            if suspect not in valid_suspects:
                return {
                    "success": False,
                    "message": "Unknown suspect."
                }

            if suspect in case["interviewed_suspects"]:
                return {
                    "success": True,
                    "duplicate": True,
                    "message": "Suspect already interviewed."
                }

            case["interviewed_suspects"].append(suspect)

            self._record_event(
                case,
                "suspect_interview",
                event_id
            )

            return {
                "success": True,
                "message": "Suspect interview recorded.",
                "suspect": suspect,
                "progress": self.get_progress(case_id)
            }

    # --------------------------------------------------------
    # INVESTIGATION PROGRESS
    # --------------------------------------------------------

    def get_progress(self, case_id):
        case_id = self._string(case_id)

        with self._lock:
            case = self._cases.get(case_id)

            if not case:
                return {}

            return {
                "case_id": case_id,
                "collected_evidence": list(
                    case["collected_evidence"]
                ),
                "interviewed_suspects": list(
                    case["interviewed_suspects"]
                ),
                "status": case["status"],
                "started_at": case["started_at"],
                "completed_at": case["completed_at"],
                "evidence_count": len(
                    case["collected_evidence"]
                ),
                "interview_count": len(
                    case["interviewed_suspects"]
                ),
                "total_evidence": len(case["evidence"]),
                "total_suspects": len(case["suspects"]),
            }

    # --------------------------------------------------------
    # EVIDENCE COMPLETION CHECK
    # --------------------------------------------------------

    def check_evidence_completion(self, case_id):
        case = self.get_case(case_id)

        if not case:
            return False

        return (
            len(case["evidence"]) > 0
            and len(case["collected_evidence"])
            == len(case["evidence"])
        )

    # --------------------------------------------------------
    # INTERVIEW COMPLETION CHECK
    # --------------------------------------------------------

    def check_interview_completion(self, case_id):
        case = self.get_case(case_id)

        if not case:
            return False

        return (
            len(case["suspects"]) > 0
            and len(case["interviewed_suspects"])
            == len(case["suspects"])
        )

    # --------------------------------------------------------
    # INVESTIGATION REPORT
    # --------------------------------------------------------

    def generate_report(self, case_id):
        case = self.get_case(case_id)

        if not case:
            return {
                "success": False,
                "message": "Case not found."
            }

        return {
            "success": True,
            "case_id": case_id,
            "case_type": case["case_type"],
            "location": case["location"],
            "status": case["status"],
            "evidence": case["collected_evidence"],
            "interviews": case["interviewed_suspects"],
            "evidence_complete": self.check_evidence_completion(
                case_id
            ),
            "interviews_complete": self.check_interview_completion(
                case_id
            ),
            "event_count": len(case["events"]),
            "generated_at": self._now(),
        }


    # --------------------------------------------------------
    # FINAL ACCUSATION VERIFICATION
    # --------------------------------------------------------

    def verify_accusation(
        self,
        case_id,
        accused_suspect,
        collected_evidence=None,
        event_id=None
    ):
        case_id = self._string(case_id)
        accused_suspect = self._string(accused_suspect)

        with self._lock:
            case = self._cases.get(case_id)

            if not case:
                return {
                    "success": False,
                    "verified": False,
                    "message": "Case not registered."
                }

            if case["status"] != "In Progress":
                return {
                    "success": False,
                    "verified": False,
                    "message": "Investigation is not active."
                }

            if self._event_seen(case, event_id):
                return {
                    "success": False,
                    "verified": False,
                    "duplicate": True,
                    "message": "Accusation event already processed."
                }

            valid_suspects = []

            for item in case["suspects"]:
                if isinstance(item, dict):
                    valid_suspects.append(
                        self._string(item.get("name"))
                    )
                else:
                    valid_suspects.append(self._string(item))

            if accused_suspect not in valid_suspects:
                return {
                    "success": False,
                    "verified": False,
                    "message": "Invalid suspect."
                }

            evidence = (
                list(case["collected_evidence"])
                if collected_evidence is None
                else [
                    self._string(item)
                    for item in self._list(collected_evidence)
                ]
            )

            # Only evidence registered for this case is accepted.
            valid_evidence = {
                self._string(item)
                for item in case["evidence"]
            }

            if any(item not in valid_evidence for item in evidence):
                return {
                    "success": False,
                    "verified": False,
                    "message": "Invalid evidence submitted."
                }

            if set(evidence) != set(case["collected_evidence"]):
                return {
                    "success": False,
                    "verified": False,
                    "message": "Evidence does not match investigation records."
                }

            if not evidence:
                return {
                    "success": False,
                    "verified": False,
                    "message": "Collect evidence before accusation."
                }

            if self.service is None:
                return {
                    "success": False,
                    "verified": False,
                    "message": "MysteryService is not connected."
                }

            try:
                result = self.service.verify_solution(
                    case_id,
                    evidence,
                    accused_suspect=accused_suspect
                )
            except Exception as exc:
                return {
                    "success": False,
                    "verified": False,
                    "message": "Backend verification failed.",
                    "error": str(exc)
                }

            if not isinstance(result, dict):
                result = {
                    "success": bool(result),
                    "message": str(result)
                }

            verified = (
                result.get("success") is True
                or result.get("verified") is True
                or result.get("correct") is True
            )

            case["result"] = deepcopy(result)

            self._record_event(
                case,
                "accusation",
                event_id
            )

            if verified:
                case["status"] = "Completed"
                case["completed_at"] = self._now()

            return {
                **result,
                "success": verified,
                "verified": verified,
                "case_id": case_id,
                "message": result.get(
                    "message",
                    "Case solved successfully."
                    if verified
                    else "Accusation could not be verified."
                ),
                "progress": self.get_progress(case_id)
            }

    # --------------------------------------------------------
    # UNIFIED GAME EVENT HANDLER
    # --------------------------------------------------------

    def process_event(self, event):
        if not isinstance(event, dict):
            return {
                "success": False,
                "message": "Invalid game event."
            }

        case_id = self._string(event.get("case_id"))
        event_type = self._string(event.get("type"))
        event_id = event.get("event_id")

        if not case_id:
            return {
                "success": False,
                "message": "Missing case ID."
            }

        if event_type == "evidence_collected":
            evidence = (
                event.get("evidence")
                or event.get("evidence_name")
            )

            return self.collect_evidence(
                case_id,
                evidence,
                event_id
            )

        if event_type == "suspect_interview":
            suspect = (
                event.get("suspect")
                or event.get("suspect_name")
            )

            return self.interview_suspect(
                case_id,
                suspect,
                event_id
            )

        if event_type == "accusation":
            accused = (
                event.get("accused_suspect")
                or event.get("suspect")
            )

            return self.verify_accusation(
                case_id,
                accused,
                event.get("collected_evidence"),
                event_id
            )

        return {
            "success": False,
            "message": "Unknown event type: " + event_type
        }

    # --------------------------------------------------------
    # RESTORE PROGRESS FROM EXISTING SERVICE
    # --------------------------------------------------------

    def sync_from_service(self, case_id):
        case_id = self._string(case_id)

        if self.service is None:
            return self.get_progress(case_id)

        case = self.get_case(case_id)

        if not case:
            return {}

        try:
            external = self.service.get_investigation_progress(
                case_id
            )
        except Exception:
            return self.get_progress(case_id)

        if not isinstance(external, dict):
            return self.get_progress(case_id)

        with self._lock:
            current = self._cases.get(case_id)

            if not current:
                return {}

            evidence = external.get("collected_evidence")
            interviews = external.get("interviewed_suspects")

            if isinstance(evidence, list):
                valid = {
                    self._string(item)
                    for item in current["evidence"]
                }

                current["collected_evidence"] = list(dict.fromkeys(
                    self._string(item)
                    for item in evidence
                    if self._string(item) in valid
                ))

            if isinstance(interviews, list):
                valid_suspects = set()

                for item in current["suspects"]:
                    if isinstance(item, dict):
                        valid_suspects.add(
                            self._string(item.get("name"))
                        )
                    else:
                        valid_suspects.add(self._string(item))

                current["interviewed_suspects"] = list(dict.fromkeys(
                    self._string(item)
                    for item in interviews
                    if self._string(item) in valid_suspects
                ))

            return self.get_progress(case_id)

    # --------------------------------------------------------
    # EXPORT ALL CASES
    # --------------------------------------------------------

    def export_state(self):
        with self._lock:
            return {
                "version": self.VERSION,
                "exported_at": self._now(),
                "cases": deepcopy(self._cases)
            }

    # --------------------------------------------------------
    # IMPORT / RESTORE ALL CASES
    # --------------------------------------------------------

    def import_state(self, data):
        if not isinstance(data, dict):
            return {
                "success": False,
                "message": "Invalid backup format."
            }

        cases = data.get("cases")

        if not isinstance(cases, dict):
            return {
                "success": False,
                "message": "Backup has no valid cases."
            }

        restored = {}

        for case_id, case in cases.items():
            if not isinstance(case, dict):
                continue

            case_id = self._string(case_id)

            if not case_id:
                continue

            if case.get("case_id") != case_id:
                continue

            restored[case_id] = deepcopy(case)

        with self._lock:
            self._cases.update(restored)

        return {
            "success": True,
            "restored_cases": len(restored),
            "message": "Game progress restored."
        }

    # --------------------------------------------------------
    # STREAMLIT SESSION STATE INTEGRATION
    # --------------------------------------------------------

    @staticmethod
    def get_session_instance(mystery_service, session_state):
        key = "mysteryverse_game_integration"

        instance = session_state.get(key)

        if not isinstance(instance, GameIntegration):
            instance = GameIntegration(mystery_service)
            session_state[key] = instance
        else:
            instance.service = mystery_service

        return instance

    # --------------------------------------------------------
    # GAME STATUS
    # --------------------------------------------------------

    def get_game_status(self, case_id):
        case = self.get_case(case_id)

        if not case:
            return {
                "success": False,
                "message": "Case not found."
            }

        return {
            "success": True,
            "case_id": case_id,
            "status": case["status"],
            "evidence_complete": self.check_evidence_completion(
                case_id
            ),
            "interviews_complete": self.check_interview_completion(
                case_id
            ),
            "progress": self.get_progress(case_id),
            "result": deepcopy(case["result"])
        }

    # --------------------------------------------------------
    # RESET ONE CASE
    # --------------------------------------------------------

    def reset_case(self, case_id):
        case_id = self._string(case_id)

        with self._lock:
            if case_id not in self._cases:
                return False

            del self._cases[case_id]
            return True

    # --------------------------------------------------------
    # RESET ALL CASES
    # --------------------------------------------------------

    def reset_all(self):
        with self._lock:
            self._cases.clear()
            self._events.clear()
            return True


# ============================================================
# END OF MYSTERYVERSE GAME INTEGRATION ENGINE
# ============================================================

