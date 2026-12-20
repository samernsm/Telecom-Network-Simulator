
import pytest

from simulator.network_generator import NetworkSimulator
from simulator.fault_injector import FaultInjector
from app.services.alarm_engine import AlarmEngine

from app.models.alarm import AlarmType, AlarmSeverity


@pytest.fixture
def station():
    simulator = NetworkSimulator(number_of_stations=1, seed=42)
    return simulator.generate_stations()[0]


@pytest.fixture
def alarm_engine():
    return AlarmEngine()


def test_healthy_station_has_no_alarms(station, alarm_engine):
    alarms = alarm_engine.analyze_station(station)

    assert alarms == []


def test_station_down_generates_critical_alarm(station, alarm_engine):
    FaultInjector.station_down(station)

    alarms = alarm_engine.analyze_station(station)

    assert len(alarms) == 1
    assert alarms[0].alarm_type == AlarmType.STATION_DOWN
    assert alarms[0].severity == AlarmSeverity.CRITICAL


@pytest.mark.parametrize(
    "fault_method,alarm_type",
    [
        (FaultInjector.high_latency, AlarmType.HIGH_LATENCY),
        (FaultInjector.high_packet_loss, AlarmType.HIGH_PACKET_LOSS),
        (FaultInjector.high_cpu, AlarmType.HIGH_CPU),
    ],
)
def test_fault_generates_correct_alarm(
    station,
    alarm_engine,
    fault_method,
    alarm_type,
):
    fault_method(station)

    alarms = alarm_engine.analyze_station(station)

    assert any(alarm.alarm_type == alarm_type for alarm in alarms)
