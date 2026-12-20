
from pydantic import BaseModel


class StationResponse(BaseModel):
    station_id: str
    name: str
    technology: str
    status: str
    latency_ms: float
    packet_loss: float
    cpu_usage: float
    memory_usage: float
    signal_strength: float
