# Copyright 2026 Juan Pablo Ramirez
# SPDX-License-Identifier: MIT

from dataclasses import dataclass, field
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Device file separator
DEVICE_SEPARATOR = "|"


@dataclass
class Device:
    ip: str
    name: str


class Settings(BaseSettings):
    devices: list[Device] = field(default_factory=list)
    SLEEP_DURATION: int = 30
    DEVICE_NAMES_FILE: str = ".devices"
    DB_FILE: str = "telemetry.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


def load_devices(devices_file_location: str) -> None:
    """ Load devices from the .devices file.
    """
    devices_file = Path(devices_file_location)
    if not devices_file.exists():
        return
    
    with devices_file.open("r") as f:
        settings.devices = [
            Device(
                ip=line.split(DEVICE_SEPARATOR)[0].strip(),
                name=line.split(DEVICE_SEPARATOR)[1].strip(),
            )
            for line in f
            if DEVICE_SEPARATOR in line and line.strip()
        ]


settings = Settings()
