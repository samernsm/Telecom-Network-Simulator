from simulator.network_generator import NetworkSimulator
from simulator.fault_injector import FaultInjector
from app.services.alarm_engine import AlarmEngine
from app.services.network_report import NetworkReport


def test_healthy_network_report():

    simulator = NetworkSimulator(number_of_stations=5, seed=42)
    stations = simulator.generate_stations()

    alarm_engine = AlarmEngine()
    alarms = alarm_engine.analyze_network(stations)

    report = NetworkReport()
    summary = report.generate_summary(stations, alarms)

    assert summary["total_stations"] == 5
    assert summary["healthy_stations"] == 5
    assert summary["unhealthy_stations"] == 0
    assert summary["health_rate"] == 100.0
    assert summary["total_alarms"] == 0


def test_unhealthy_network_report():

    simulator = NetworkSimulator(number_of_stations=5, seed=42)
    stations = simulator.generate_stations()

    FaultInjector.station_down(stations[0])
    FaultInjector.high_latency(stations[1])

    alarm_engine = AlarmEngine()
    alarms = alarm_engine.analyze_network(stations)

    report = NetworkReport()
    summary = report.generate_summary(stations, alarms)

    assert summary["total_stations"] == 5
    assert summary["healthy_stations"] == 3
    assert summary["unhealthy_stations"] == 2
    assert summary["health_rate"] == 60.0
    assert summary["total_alarms"] == 2
    assert summary["critical_alarms"] == 1
    assert summary["major_alarms"] == 1


def test_empty_network_report():

    stations = []
    alarms = []

    report = NetworkReport()
    summary = report.generate_summary(stations, alarms)

    assert summary["total_stations"] == 0
    assert summary["healthy_stations"] == 0
    assert summary["unhealthy_stations"] == 0
    assert summary["health_rate"] == 0
    assert summary["total_alarms"] == 0