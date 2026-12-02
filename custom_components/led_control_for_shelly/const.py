"""Constants for LED Control for Shelly."""

from __future__ import annotations

from datetime import timedelta
from typing import Final

DOMAIN: Final = "led_control_for_shelly"
CONF_REMOVE_CREDENTIALS: Final = "remove_credentials"
DEFAULT_ENABLED_LED_MODE: Final = "switch"
LED_MODE_OFF: Final = "off"
ENABLED_LED_MODES: Final = ("power", "switch")
RPC_TIMEOUT: Final = 10.0
UPDATE_INTERVAL: Final = timedelta(minutes=5)
