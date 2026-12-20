 
from app.models.alarm import Alarm, AlarmSeverity, AlarmType
from app.models.network_station import NetworkStatus
from app.config import THRESHOLDS
from app.logger import get_logger


logger = get_logger(__name__)


class AlarmEngine:

    def _log_alarm(self, alarm: Alarm):
        message = (
            f"{alarm.station_id} | "
            f"{alarm.alarm_type.value} | "
            f"Metric={alarm.metric_value} | "
            f"Threshold={alarm.threshold}"
        )

        if alarm.severity == AlarmSeverity.CRITICAL:
            logger.critical(message)

        elif alarm.severity == AlarmSeverity.MAJOR:
            logger.warning(message)

        elif alarm.severity == AlarmSeverity.MINOR:
            logger.info(message)

    def analyze_station(self, station) -> list[Alarm]:

        alarms = []

        if station.status == NetworkStatus.DOWN:
            alarms.append(
                Alarm(
                    station_id=station.station_id,
                    alarm_type=AlarmType.STATION_DOWN,
                    severity=AlarmSeverity.CRITICAL,
                    description="Network station is down",
                    metric_value=station.status.value,
                    threshold=NetworkStatus.ACTIVE.value,
                )
            )

        if station.latency_ms > THRESHOLDS.max_latency_ms:
            alarms.append(
                Alarm(
                    station_id=station.station_id,
                    alarm_type=AlarmType.HIGH_LATENCY,
                    severity=AlarmSeverity.MAJOR,
                    description="Latency exceeded the threshold",
                    metric_value=station.latency_ms,
                    threshold=THRESHOLDS.max_latency_ms,
                )
            )

        if station.packet_loss > THRESHOLDS.max_packet_loss:
            alarms.append(
                Alarm(
                    station_id=station.station_id,
                    alarm_type=AlarmType.HIGH_PACKET_LOSS,
                    severity=AlarmSeverity.MAJOR,
                    description="Packet loss exceeded the threshold",
                    metric_value=station.packet_loss,
                    threshold=THRESHOLDS.max_packet_loss,
                )
            )

        if station.cpu_usage > THRESHOLDS.max_cpu_usage:
            alarms.append(
                Alarm(
                    station_id=station.station_id,
                    alarm_type=AlarmType.HIGH_CPU,
                    severity=AlarmSeverity.MAJOR,
                    description="CPU usage exceeded the threshold",
                    metric_value=station.cpu_usage,
                    threshold=THRESHOLDS.max_cpu_usage,
                )
            )

        if station.memory_usage > THRESHOLDS.max_memory_usage:
            alarms.append(
                Alarm(
                    station_id=station.station_id,
                    alarm_type=AlarmType.HIGH_MEMORY,
                    severity=AlarmSeverity.MAJOR,
                    description="Memory usage exceeded the threshold",
                    metric_value=station.memory_usage,
                    threshold=THRESHOLDS.max_memory_usage,
                )
            )

        if station.signal_strength < THRESHOLDS.min_signal_strength:
            alarms.append(
                Alarm(
                    station_id=station.station_id,
                    alarm_type=AlarmType.LOW_SIGNAL,
                    severity=AlarmSeverity.MINOR,
                    description="Signal strength is below the threshold",
                    metric_value=station.signal_strength,
                    threshold=THRESHOLDS.min_signal_strength,
                )
            )

        # Log all detected alarms
        for alarm in alarms:
            self._log_alarm(alarm)

        return alarms

    def analyze_network(self, stations) -> list[Alarm]:

        all_alarms = []

        logger.info("Starting network alarm analysis")

        for station in stations:
            all_alarms.extend(self.analyze_station(station))

        logger.info(
            "Network alarm analysis completed | Total alarms=%s",
            len(all_alarms),
        )

        return all_alarms
