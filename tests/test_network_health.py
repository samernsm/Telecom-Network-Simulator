 
import pytest

from simulator.network_generator import NetworkSimulator
from simulator.fault_injector import FaultInjector


def create_station():
    simulator = NetworkSimulator(number_of_stations=1, seed=42)
    return simulator.generate_stations()[0]


def test_healthy_station():
    station = create_station()

    assert station.is_healthy() is True


def test_station_down():
    station = create_station()

    FaultInjector.station_down(station)

    assert station.is_healthy() is False


@pytest.mark.parametrize(
    "attribute,value,expected",
    [
        # Latency boundaries
        ("latency_ms", 99.99, True),
        ("latency_ms", 100.00, True),
        ("latency_ms", 100.01, False),

        # Packet loss boundaries
        ("packet_loss", 1.99, True),
        ("packet_loss", 2.00, True),
        ("packet_loss", 2.01, False),

        # CPU boundaries
        ("cpu_usage", 79.99, True),
        ("cpu_usage", 80.00, True),
        ("cpu_usage", 80.01, False),

        # Memory boundaries
        ("memory_usage", 84.99, True),
        ("memory_usage", 85.00, True),
        ("memory_usage", 85.01, False),

        # Signal boundaries (higher is better)
        ("signal_strength", -99.99, True),
        ("signal_strength", -100.00, True),
        ("signal_strength", -100.01, False),
    ],
)
def test_kpi_thresholds(attribute, value, expected):
    station = create_station()

    setattr(station, attribute, value)

    assert station.is_healthy() is expected
