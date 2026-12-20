
from dataclasses import dataclass
from enum import Enum


class AlarmSeverity(Enum):
    CRITICAL = "CRITICAL"
    MAJOR = "MAJOR"
    MINOR = "MINOR"


class AlarmType(Enum):
    STATION_DOWN = "STATION_DOWN"
    HIGH_LATENCY = "HIGH_LATENCY"
    HIGH_PACKET_LOSS = "HIGH_PACKET_LOSS"
    HIGH_CPU = "HIGH_CPU"
    HIGH_MEMORY = "HIGH_MEMORY"
    LOW_SIGNAL = "LOW_SIGNAL"


@dataclass
class Alarm:
    station_id: str
    alarm_type: AlarmType
    severity: AlarmSeverity
    description: str
    metric_value: float | str
    threshold: float | str

    def to_dict(self):
        return {
            "station_id": self.station_id,
            "alarm_type": self.alarm_type.value,
            "severity": self.severity.value,
            "description": self.description,
            "metric_value": self.metric_value,
            "threshold": self.threshold,
        }
