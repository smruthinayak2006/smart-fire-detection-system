"""
============================================================

ESP32 Smart Greenhouse Automation
Simulation Provider

============================================================
"""

from datetime import datetime

from models import SensorData


class SimulationProvider:
    """
    Cycles through realistic greenhouse conditions.
    """

    def __init__(self):

        self.index = 0

        self.samples = [

            {
                "temperature": 24.0,
                "humidity": 65.0,
                "soil_moisture": 82.0,
                "pump": False,
                "fan": False,
                "grow_light": False,
                "alarm": False,
                "status": "GOOD",
                "description": "Optimal Greenhouse Conditions"
            },

            {
                "temperature": 27.0,
                "humidity": 58.0,
                "soil_moisture": 34.0,
                "pump": True,
                "fan": False,
                "grow_light": True,
                "alarm": False,
                "status": "MODERATE",
                "description": "Soil Moisture Low"
            },

            {
                "temperature": 35.0,
                "humidity": 48.0,
                "soil_moisture": 42.0,
                "pump": False,
                "fan": True,
                "grow_light": False,
                "alarm": False,
                "status": "MODERATE",
                "description": "High Temperature Detected"
            },

            {
                "temperature": 41.0,
                "humidity": 35.0,
                "soil_moisture": 18.0,
                "pump": True,
                "fan": True,
                "grow_light": True,
                "alarm": True,
                "status": "EXTREME",
                "description": "Critical Greenhouse Conditions"
            },

            {
                "temperature": 26.0,
                "humidity": 72.0,
                "soil_moisture": 65.0,
                "pump": False,
                "fan": False,
                "grow_light": False,
                "alarm": False,
                "status": "GOOD",
                "description": "Greenhouse Stable"
            }

        ]

    def _next_reading(self):

        reading = self.samples[self.index]

        self.index = (

            self.index + 1

        ) % len(self.samples)

        return reading

    def get_sensor_data(self):

        data = self._next_reading()

        return SensorData(

            temperature=data["temperature"],

            humidity=data["humidity"],

            soil_moisture=data["soil_moisture"],

            pump=data["pump"],

            fan=data["fan"],

            grow_light=data["grow_light"],

            alarm=data["alarm"],

            status=data["status"],

            description=data["description"],

            ip="Simulation",

            online=False,

            simulated=True,

            timestamp=datetime.now().strftime(

                "%H:%M:%S"

            )

        )


simulation_provider = SimulationProvider()