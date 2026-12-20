from dataclasses import dataclass


@dataclass(frozen=True)
class NetworkThresholds:
    max_latency_ms: float = 100.0
    max_packet_loss: float = 2.0
    max_cpu_usage: float = 80.0
    max_memory_usage: float = 85.0
    min_signal_strength: float = -100.0


THRESHOLDS = NetworkThresholds()