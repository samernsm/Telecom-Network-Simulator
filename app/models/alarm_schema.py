
from pydantic import BaseModel


class AlarmResponse(BaseModel):
    station_id: str
    alarm_type: str
    severity: str
    description: str
    metric_value: float | str
    threshold: float | str
