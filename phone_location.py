#!/usr/bin/env python3
"""Metadata-only phone number location lookup."""
from __future__ import annotations

from typing import Any


class PhoneNumberLocationTool:
    """Look up numbering-plan metadata without searching for an owner."""

    def lookup(self, number: str) -> dict[str, Any]:
        try:
            import phonenumbers
            from phonenumbers import carrier, geocoder, timezone
        except ImportError as exc:
            raise RuntimeError(
                "Phone lookup dependency is missing; install requirements.txt"
            ) from exc

        try:
            parsed = phonenumbers.parse(number, None)
        except phonenumbers.NumberParseException as exc:
            raise ValueError(f"invalid phone number: {exc}") from exc

        if not phonenumbers.is_valid_number(parsed):
            raise ValueError("number is not valid according to numbering metadata")

        return {
            "number": phonenumbers.format_number(
                parsed, phonenumbers.PhoneNumberFormat.E164
            ),
            "country": geocoder.country_name_for_number(parsed, "en"),
            "region": geocoder.description_for_number(parsed, "en"),
            "carrier": carrier.name_for_number(parsed, "en"),
            "time_zones": list(timezone.time_zones_for_number(parsed)),
            "is_valid": True,
            "is_possible": phonenumbers.is_possible_number(parsed),
            "source": "Google libphonenumber numbering metadata",
            "limitation": (
                "Numbering metadata is approximate; it does not identify the "
                "subscriber or their current location."
            ),
        }


class PhoneLocationAgent:
    """Agent wrapper that presents conservative results from the lookup tool."""

    def __init__(self, tool: PhoneNumberLocationTool | None = None):
        self.tool = tool or PhoneNumberLocationTool()

    def lookup(self, number: str) -> dict[str, Any]:
        return self.tool.lookup(number)
