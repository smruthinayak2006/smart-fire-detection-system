"""
============================================================

ESP32 Smart Greenhouse Automation
Data Models

============================================================
"""

from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class SensorData:
    """
    Represents a validated greenhouse sensor reading.
    """

    # Environmental Data
    temperature: float
    humidity: float
    soil_moisture: float

    # Automation Outputs
    pump: bool
    fan: bool
    grow_light: bool
    alarm: bool

    # Greenhouse Status
    status: str
    description: str

    # Connection
    ip: str
    online: bool
    simulated: bool
    timestamp: str

    def to_dict(self) -> dict:
        return asdict(self)


def create_offline_data() -> SensorData:
    """
    Create default data when the ESP32
    cannot be reached.
    """

    return SensorData(

        temperature=0.0,
        humidity=0.0,
        soil_moisture=0.0,

        pump=False,
        fan=False,
        grow_light=False,
        alarm=False,

        status="OFFLINE",
        description="ESP32 is not reachable.",

        ip="--",
        online=False,
        simulated=False,

        timestamp=datetime.now().strftime("%H:%M:%S")

    )