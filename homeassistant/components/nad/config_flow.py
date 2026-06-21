"""Config flow for NAD integration."""

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_HOST, CONF_PORT, CONF_TYPE
from homeassistant.helpers.selector import (
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    SerialPortSelector,
    TextSelector,
    TextSelectorConfig,
)

DOMAIN = "nad"

DEFAULT_TYPE = "RS232"
DEFAULT_SERIAL_PORT = "/dev/ttyUSB0"
DEFAULT_PORT = 53
DEFAULT_NAME = "NAD Receiver"
DEFAULT_MIN_VOLUME = -92
DEFAULT_MAX_VOLUME = -20
DEFAULT_VOLUME_STEP = 4

CONF_SERIAL_PORT = "serial_port"
CONF_MIN_VOLUME = "min_volume"
CONF_MAX_VOLUME = "max_volume"
CONF_VOLUME_STEP = "volume_step"
CONF_SOURCE_DICT = "sources"


class NadConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for NAD."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the initial connection type selection."""
        if user_input is not None:
            if user_input[CONF_TYPE] == "RS232":
                return await self.async_step_rs232()
            if user_input[CONF_TYPE] == "Telnet":
                return await self.async_step_telnet()
            if user_input[CONF_TYPE] == "TCP":
                return await self.async_step_tcp()

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_TYPE, default=DEFAULT_TYPE): SelectSelector(
                        SelectSelectorConfig(
                            options=[
                                SelectOptionDict(
                                    value="RS232",
                                    label="RS232 (Serial / ESPHome Serial Proxy)",
                                ),
                                SelectOptionDict(value="Telnet", label="Telnet"),
                                SelectOptionDict(
                                    value="TCP", label="TCP (NAD network amplifiers)"
                                ),
                            ],
                            mode=SelectSelectorMode.DROPDOWN,
                        )
                    ),
                }
            ),
        )

    async def async_step_rs232(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Configure RS232 / serial proxy connection."""
        errors: dict[str, str] = {}

        if user_input is not None:
            return self.async_create_entry(
                title=DEFAULT_NAME,
                data={
                    CONF_TYPE: "RS232",
                    CONF_SERIAL_PORT: user_input[CONF_SERIAL_PORT],
                    CONF_MIN_VOLUME: user_input.get(
                        CONF_MIN_VOLUME, DEFAULT_MIN_VOLUME
                    ),
                    CONF_MAX_VOLUME: user_input.get(
                        CONF_MAX_VOLUME, DEFAULT_MAX_VOLUME
                    ),
                    CONF_VOLUME_STEP: user_input.get(
                        CONF_VOLUME_STEP, DEFAULT_VOLUME_STEP
                    ),
                    CONF_SOURCE_DICT: {},
                },
            )

        return self.async_show_form(
            step_id="rs232",
            data_schema=vol.Schema(
                {
                    # SerialPortSelector lists local USB ports AND esphome:// proxies
                    vol.Required(
                        CONF_SERIAL_PORT, default=DEFAULT_SERIAL_PORT
                    ): SerialPortSelector(),
                    vol.Optional(
                        CONF_MIN_VOLUME, default=DEFAULT_MIN_VOLUME
                    ): vol.Coerce(int),
                    vol.Optional(
                        CONF_MAX_VOLUME, default=DEFAULT_MAX_VOLUME
                    ): vol.Coerce(int),
                    vol.Optional(
                        CONF_VOLUME_STEP, default=DEFAULT_VOLUME_STEP
                    ): vol.Coerce(int),
                }
            ),
            errors=errors,
        )

    async def async_step_telnet(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Configure Telnet connection."""
        if user_input is not None:
            return self.async_create_entry(
                title=DEFAULT_NAME,
                data={
                    CONF_TYPE: "Telnet",
                    CONF_HOST: user_input[CONF_HOST],
                    CONF_PORT: user_input.get(CONF_PORT, DEFAULT_PORT),
                    CONF_MIN_VOLUME: user_input.get(
                        CONF_MIN_VOLUME, DEFAULT_MIN_VOLUME
                    ),
                    CONF_MAX_VOLUME: user_input.get(
                        CONF_MAX_VOLUME, DEFAULT_MAX_VOLUME
                    ),
                    CONF_VOLUME_STEP: user_input.get(
                        CONF_VOLUME_STEP, DEFAULT_VOLUME_STEP
                    ),
                    CONF_SOURCE_DICT: {},
                },
            )

        return self.async_show_form(
            step_id="telnet",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_HOST): TextSelector(TextSelectorConfig()),
                    vol.Optional(CONF_PORT, default=DEFAULT_PORT): vol.Coerce(int),
                    vol.Optional(
                        CONF_MIN_VOLUME, default=DEFAULT_MIN_VOLUME
                    ): vol.Coerce(int),
                    vol.Optional(
                        CONF_MAX_VOLUME, default=DEFAULT_MAX_VOLUME
                    ): vol.Coerce(int),
                    vol.Optional(
                        CONF_VOLUME_STEP, default=DEFAULT_VOLUME_STEP
                    ): vol.Coerce(int),
                }
            ),
        )

    async def async_step_tcp(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Configure TCP connection (NAD network amplifiers)."""
        if user_input is not None:
            return self.async_create_entry(
                title=DEFAULT_NAME,
                data={
                    CONF_TYPE: "TCP",
                    CONF_HOST: user_input[CONF_HOST],
                    CONF_MIN_VOLUME: user_input.get(
                        CONF_MIN_VOLUME, DEFAULT_MIN_VOLUME
                    ),
                    CONF_MAX_VOLUME: user_input.get(
                        CONF_MAX_VOLUME, DEFAULT_MAX_VOLUME
                    ),
                    CONF_VOLUME_STEP: user_input.get(
                        CONF_VOLUME_STEP, DEFAULT_VOLUME_STEP
                    ),
                    CONF_SOURCE_DICT: {},
                },
            )

        return self.async_show_form(
            step_id="tcp",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_HOST): TextSelector(TextSelectorConfig()),
                    vol.Optional(
                        CONF_MIN_VOLUME, default=DEFAULT_MIN_VOLUME
                    ): vol.Coerce(int),
                    vol.Optional(
                        CONF_MAX_VOLUME, default=DEFAULT_MAX_VOLUME
                    ): vol.Coerce(int),
                    vol.Optional(
                        CONF_VOLUME_STEP, default=DEFAULT_VOLUME_STEP
                    ): vol.Coerce(int),
                }
            ),
        )

    async def async_step_import(
        self, import_config: dict[str, Any]
    ) -> ConfigFlowResult:
        """Import from YAML configuration."""
        return self.async_create_entry(
            title=DEFAULT_NAME,
            data=import_config,
        )
