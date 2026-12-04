"""DeviceInfo as a mapping (Home Assistant up to 2026.11) and as a dataclass (2026.12+), whose
unpacking is deprecated and stops working in 2027.12 (#38)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from homeassistant.helpers.device_registry import DeviceInfo

from custom_components.skolengo.const import DOMAIN
from custom_components.skolengo.entity import device_info_dict

EXPECTED = {"identifiers": {(DOMAIN, "ESKO-P-child-1")}, "name": "Lou MARTIN"}


@dataclass
class _DataclassDeviceInfo:
    """The shape of DeviceInfo in Home Assistant 2026.12: a dataclass whose ``as_dict`` returns the
    fields that are set."""

    identifiers: set[tuple[str, str]] = field(default_factory=set)
    name: str | None = None
    model: str | None = None

    def as_dict(self) -> dict[str, Any]:
        return {k: v for k, v in vars(self).items() if v is not None}

    def keys(self) -> Any:  # what a ``**`` unpacking would call
        raise AssertionError("a dataclass DeviceInfo is unpacked")


def test_device_info_as_installed() -> None:
    """The DeviceInfo of the installed Home Assistant (mapping or dataclass)."""
    info = DeviceInfo(identifiers={(DOMAIN, "ESKO-P-child-1")}, name="Lou MARTIN")
    assert device_info_dict(info) == EXPECTED


def test_device_info_as_a_dataclass() -> None:
    """Converted through as_dict, never unpacked."""
    info = _DataclassDeviceInfo(identifiers={(DOMAIN, "ESKO-P-child-1")}, name="Lou MARTIN")
    assert device_info_dict(info) == EXPECTED
