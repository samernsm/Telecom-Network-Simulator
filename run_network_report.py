from simulator.network_generator import NetworkSimulator
from simulator.fault_injector import FaultInjector

from app.services.alarm_engine import AlarmEngine
from app.services.network_report import NetworkReport
from app.services.csv_exporter import CSVExporter

# 1. Generate network stations
simulator = NetworkSimulator(number_of_stations=10, seed=42)
stations = simulator.generate_stations()


# 2. Inject network faults
FaultInjector.station_down(stations[1])
FaultInjector.high_latency(stations[3])
FaultInjector.high_packet_loss(stations[5])
FaultInjector.high_cpu(stations[7])


# 3. Analyze network alarms
alarm_engine = AlarmEngine()
alarms = alarm_engine.analyze_network(stations)

# Export alarms to CSV
exporter = CSVExporter()
csv_file = exporter.export_alarms(alarms)

print(f"\nCSV Report saved to: {csv_file}")



# 4. Generate network summary
report = NetworkReport()
summary = report.generate_summary(stations, alarms)


# 5. Display report
print("\n" + "=" * 40)
print("         NETWORK SUMMARY")
print("=" * 40)

print(f"Total Stations     : {summary['total_stations']}")
print(f"Healthy Stations   : {summary['healthy_stations']}")
print(f"Unhealthy Stations : {summary['unhealthy_stations']}")
print(f"Network Health    : {summary['health_rate']}%")

print("\n" + "=" * 40)
print("          ALARM SUMMARY")
print("=" * 40)

print(f"Total Alarms    : {summary['total_alarms']}")
print(f"Critical Alarms : {summary['critical_alarms']}")
print(f"Major Alarms    : {summary['major_alarms']}")
print(f"Minor Alarms    : {summary['minor_alarms']}")

print("=" * 40)



# 6. Display alarm details
print("\n" + "=" * 70)
print("                      ALARM DETAILS")
print("=" * 70)

for alarm in alarms:
    print(f"Station ID : {alarm.station_id}")
    print(f"Type       : {alarm.alarm_type.value}")
    print(f"Severity   : {alarm.severity.value}")
    print(f"Metric     : {alarm.metric_value}")
    print(f"Threshold  : {alarm.threshold}")
    print(f"Description: {alarm.description}")
    print("-" * 70)