
import pytest

from core.security_engine import SecurityEngine


def test_valid_input():
    engine = SecurityEngine()
    result = engine.validate_input("Hello Mystery")

    assert result["valid"] is True


def test_invalid_input():
    engine = SecurityEngine()

    assert engine.validate_input("")["valid"] is False
    assert engine.validate_input(123)["valid"] is False


def test_long_input():
    engine = SecurityEngine()

    result = engine.validate_input("A" * 2001)

    assert result["valid"] is False


def test_case_id():
    engine = SecurityEngine()

    assert engine.validate_case_id(
        "550e8400-e29b-41d4-a716-446655440000"
    )

    assert not engine.validate_case_id("CASE-01")


def test_mask_sensitive_data():
    engine = SecurityEngine()

    assert engine.mask_sensitive_data("12345678") == "****5678"


def test_text_list():
    engine = SecurityEngine()

    assert engine.validate_text_list(
        ["Clue", "Evidence"]
    )["valid"] is True

    assert engine.validate_text_list(
        ["Clue", ""]
    )["valid"] is False


def test_redact_email():
    engine = SecurityEngine()

    result = engine.redact_sensitive_data(
        "Contact test@example.com"
    )

    assert "test@example.com" not in result
    assert "[REDACTED EMAIL]" in result


def test_invalid_characters():
    engine = SecurityEngine()

    result = engine.validate_input("Hello\x00World")

    assert result["valid"] is False


def test_redact_phone():
    engine = SecurityEngine()

    result = engine.redact_sensitive_data(
        "Contact 9876543210"
    )

    assert "9876543210" not in result
    assert "[REDACTED PHONE]" in result
