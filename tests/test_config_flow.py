"""Tests for the Shelly Status LED Control configuration flow."""

from dataclasses import replace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from aioshelly.exceptions import DeviceConnectionError, InvalidAuthError
from homeassistant.config_entries import ConfigEntryState
from homeassistant.const import CONF_DEVICE_ID, CONF_HOST, CONF_PASSWORD, CONF_USERNAME
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.shelly_led_control.api import (
    ShellyDeviceInfo,
    ShellyUnsupportedDeviceError,
)
from custom_components.shelly_led_control.const import CONF_REMOVE_CREDENTIALS, DOMAIN

TEST_MAC = "aa:bb:cc:dd:ee:ff"

pytestmark = pytest.mark.usefixtures("enable_custom_integrations")


@pytest.fixture
def wifi_entry(hass: HomeAssistant) -> MockConfigEntry:
    """Register a Wi-Fi entry waiting to retry setup at its previous address."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Waschmaschine",
        unique_id=TEST_MAC,
        data={
            CONF_HOST: "192.0.2.10",
            CONF_USERNAME: "admin",
            CONF_PASSWORD: "secret",
            "mac": TEST_MAC,
        },
        state=ConfigEntryState.SETUP_RETRY,
    )
    entry.add_to_hass(hass)
    return entry


@pytest.mark.asyncio
async def test_user_flow_creates_entry(hass) -> None:
    """Create a config entry after validating a supported Shelly device."""
    device_info = ShellyDeviceInfo(
        mac=TEST_MAC,
        model="SNSW-001P16EU",
        name="Waschmaschine",
        firmware_version="1.6.1",
    )
    user_input = {
        CONF_HOST: "192.0.2.10",
        CONF_USERNAME: "admin",
        CONF_PASSWORD: "secret",
    }

    with (
        patch(
            "custom_components.shelly_led_control.config_flow.async_validate_input",
            new=AsyncMock(return_value=device_info),
        ),
        patch(
            "custom_components.shelly_led_control.async_setup_entry",
            new=AsyncMock(return_value=True),
        ),
    ):
        result = await hass.config_entries.flow.async_init(
            DOMAIN, context={"source": "user"}, data=user_input
        )
        await hass.async_block_till_done()

    assert result["type"] == "create_entry"
    assert result["title"] == "Waschmaschine"
    assert result["data"] == {**user_input, "mac": TEST_MAC}


@pytest.mark.asyncio
async def test_user_flow_reports_unreachable_device(hass) -> None:
    """Keep the form open and show an error when the device is unreachable."""
    with patch(
        "custom_components.shelly_led_control.config_flow.async_validate_input",
        new=AsyncMock(side_effect=DeviceConnectionError("unavailable")),
    ):
        result = await hass.config_entries.flow.async_init(
            DOMAIN,
            context={"source": "user"},
            data={CONF_HOST: "192.0.2.10", CONF_USERNAME: "admin", CONF_PASSWORD: ""},
        )

    assert result["type"] == "form"
    assert result["errors"] == {"base": "cannot_connect"}


@pytest.mark.parametrize(
    ("host", "submitted_credentials", "expected_credentials"),
    [
        pytest.param(
            "192.0.2.11", {CONF_PASSWORD: ""}, ("admin", "secret"), id="address-only"
        ),
        pytest.param(
            "192.0.2.11",
            {CONF_USERNAME: " maintainer ", CONF_PASSWORD: " new secret "},
            ("maintainer", " new secret "),
            id="address-and-credentials",
        ),
        pytest.param(
            "192.0.2.10",
            {CONF_USERNAME: "maintainer"},
            ("maintainer", "secret"),
            id="username-only",
        ),
        pytest.param(
            "192.0.2.10",
            {CONF_PASSWORD: "new secret"},
            ("admin", "new secret"),
            id="password-only",
        ),
        pytest.param(
            "192.0.2.10",
            {CONF_REMOVE_CREDENTIALS: True},
            (None, None),
            id="remove-credentials",
        ),
    ],
)
async def test_reconfigure_updates_existing_entry(
    hass: HomeAssistant,
    wifi_entry: MockConfigEntry,
    device_info: ShellyDeviceInfo,
    mock_client: MagicMock,
    host: str,
    submitted_credentials: dict[str, str | bool],
    expected_credentials: tuple[str | None, str | None],
) -> None:
    """Reload an existing entry with the address and credentials just validated."""
    result = await wifi_entry.start_reconfigure_flow(hass)

    assert wifi_entry.supports_reconfigure
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "reconfigure"
    schema = result["data_schema"]
    fields = {field.schema: field for field in schema.schema}
    assert fields[CONF_HOST].description == {"suggested_value": "192.0.2.10"}
    assert fields[CONF_USERNAME].description == {"suggested_value": "admin"}
    assert fields[CONF_PASSWORD].description is None
    assert CONF_PASSWORD not in schema({CONF_HOST: "192.0.2.10"})
    assert schema.schema[CONF_PASSWORD].config["type"] == "password"

    with (
        patch(
            "custom_components.shelly_led_control.config_flow.async_validate_input",
            return_value=replace(device_info, mac="AABBCCDDEEFF"),
        ) as validate_input,
        patch(
            "custom_components.shelly_led_control.ShellyLedClient",
            return_value=mock_client,
        ) as client,
    ):
        result = await hass.config_entries.flow.async_configure(
            result["flow_id"], {CONF_HOST: f" {host} ", **submitted_credentials}
        )
        await hass.async_block_till_done()

    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "reconfigure_successful"
    assert hass.config_entries.async_entries(DOMAIN) == [wifi_entry]
    assert wifi_entry.unique_id == TEST_MAC
    assert wifi_entry.data[CONF_HOST] == host
    assert wifi_entry.data["mac"] == TEST_MAC
    assert (wifi_entry.data.get(CONF_USERNAME), wifi_entry.data.get(CONF_PASSWORD)) == (
        expected_credentials
    )
    if expected_credentials == (None, None):
        assert CONF_USERNAME not in wifi_entry.data
        assert CONF_PASSWORD not in wifi_entry.data
    assert wifi_entry.state is ConfigEntryState.LOADED
    assert validate_input.await_args.args[1:] == (host, *expected_credentials)
    client.assert_called_once_with(hass, host, *expected_credentials)


@pytest.mark.parametrize(
    ("exception", "error"),
    [
        (DeviceConnectionError, "cannot_connect"),
        (InvalidAuthError, "invalid_auth"),
        (ShellyUnsupportedDeviceError, "unsupported_device"),
    ],
)
async def test_reconfigure_reports_validation_error(
    hass: HomeAssistant,
    wifi_entry: MockConfigEntry,
    exception: type[Exception],
    error: str,
) -> None:
    """Keep saved settings and display an error without echoing the password."""
    result = await wifi_entry.start_reconfigure_flow(hass)
    with patch(
        "custom_components.shelly_led_control.config_flow.async_validate_input",
        side_effect=exception("connection validation failed"),
    ):
        result = await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {
                CONF_HOST: "192.0.2.11",
                CONF_USERNAME: "maintainer",
                CONF_PASSWORD: "new secret",
            },
        )

    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": error}
    assert wifi_entry.data[CONF_HOST] == "192.0.2.10"
    assert wifi_entry.data[CONF_USERNAME] == "admin"
    assert wifi_entry.data[CONF_PASSWORD] == "secret"
    schema = result["data_schema"]
    fields = {field.schema: field for field in schema.schema}
    assert fields[CONF_USERNAME].description == {"suggested_value": "maintainer"}
    assert fields[CONF_PASSWORD].description is None
    assert CONF_PASSWORD not in schema({CONF_HOST: "192.0.2.11"})


async def test_reconfigure_rejects_different_shelly(
    hass: HomeAssistant, wifi_entry: MockConfigEntry, device_info: ShellyDeviceInfo
) -> None:
    """Reject a reachable Shelly whose MAC differs from the entry's unique ID."""
    result = await wifi_entry.start_reconfigure_flow(hass)
    with patch(
        "custom_components.shelly_led_control.config_flow.async_validate_input",
        return_value=replace(device_info, mac="aa:bb:cc:dd:ee:01"),
    ):
        result = await hass.config_entries.flow.async_configure(
            result["flow_id"], {CONF_HOST: "192.0.2.11"}
        )

    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "unique_id_mismatch"
    assert wifi_entry.data[CONF_HOST] == "192.0.2.10"


async def test_reconfigure_wave_aborts(hass: HomeAssistant) -> None:
    """Explain that a Wave entry has no Wi-Fi address to edit."""
    entry = MockConfigEntry(domain=DOMAIN, data={CONF_DEVICE_ID: "wave_device"})
    entry.add_to_hass(hass)

    result = await entry.start_reconfigure_flow(hass)

    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "reconfigure_wave_device"
