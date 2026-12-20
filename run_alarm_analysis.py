
from simulator.network_generator import NetworkSimulator
from simulator.fault_injector import FaultInjector
from app.services.alarm_engine import AlarmEngine


simulator = NetworkSimulator(number_of_stations=10, seed=42)
stations = simulator.generate_stations()

# Inject faults
FaultInjector.station_down(stations[1])
FaultInjector.high_latency(stations[3], 250)
FaultInjector.high_packet_loss(stations[5], 15)
FaultInjector.high_cpu(stations[7], 98)

alarm_engine = AlarmEngine()
alarms = alarm_engine.analyze_network(stations)

print("\n" + "=" * 70)
print("NETWORK ALARM REPORT")
print("=" * 70)

for alarm in alarms:
    print(
        f"{alarm.station_id} | "
        f"{alarm.alarm_type.value:20} | "
        f"{alarm.severity.value:8} | "
        f"Value: {alarm.metric_value} | "
        f"Threshold: {alarm.threshold}"
    )

print("\nTotal Alarms:", len(alarms))
