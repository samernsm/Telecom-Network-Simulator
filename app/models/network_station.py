
from dataclasses import dataclass
from enum import Enum
from app.config import THRESHOLDS

class NetworkStatus(Enum):
    ACTIVE = "ACTIVE"
    DOWN = "DOWN"
    DEGRADED = "DEGRADED"


class Technology(Enum):
    LTE = "LTE"
    FIVE_G = "5G"


@dataclass
class NetworkStation:
    station_id: str
    name: str
    technology: Technology
    status: NetworkStatus = NetworkStatus.ACTIVE

    latency_ms: float = 0.0
    packet_loss: float = 0.0
    cpu_usage: float = 0.0
    memory_usage: float = 0.0
    signal_strength: float = -70.0

    def is_healthy(self) -> bool:
       return (
        self.status == NetworkStatus.ACTIVE
        and self.latency_ms <= THRESHOLDS.max_latency_ms
        and self.packet_loss <= THRESHOLDS.max_packet_loss
        and self.cpu_usage <= THRESHOLDS.max_cpu_usage
        and self.memory_usage <= THRESHOLDS.max_memory_usage
        and self.signal_strength >= THRESHOLDS.min_signal_strength
    )
