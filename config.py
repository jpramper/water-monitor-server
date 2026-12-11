# Copyright 2026 Juan Pablo Ramirez
# SPDX-License-Identifier: MIT

from dataclasses import dataclass, field
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


@dataclass
class Device:
    ip: str
    name: str


class Settings(BaseSettings):
    devices: list[Device] = field(default_factory=list)
    SLEEP_DURATION: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


def load_devices() -> None:
    """ Load devices from the .devices file.
    """
    devices_file = Path(".devices")
    if not devices_file.exists():
        return
    
    with devices_file.open("r") as f:
        settings.devices = [
            Device(
                ip=line.split("|")[0].strip(),
                name=line.split("|")[1].strip(),
            )
            for line in f
            if line.strip()
        ]


settings = Settings()
