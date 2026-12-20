
from simulator.network_generator import NetworkSimulator
from simulator.fault_injector import FaultInjector


simulator = NetworkSimulator(number_of_stations=10)

stations = simulator.generate_stations()

# Inject simulated network faults
FaultInjector.station_down(stations[1])
FaultInjector.high_latency(stations[3])
FaultInjector.high_packet_loss(stations[5])
FaultInjector.high_cpu(stations[7])


print("=" * 70)
print("TELECOM NETWORK HEALTH MONITOR")
print("=" * 70)

for station in stations:

    health = "HEALTHY" if station.is_healthy() else "UNHEALTHY"

    print(
        f"{station.station_id} | "
        f"{station.technology.value:3} | "
        f"Status: {station.status.value:9} | "
        f"Latency: {station.latency_ms:6.2f} ms | "
        f"Packet Loss: {station.packet_loss:5.2f}% | "
        f"CPU: {station.cpu_usage:5.2f}% | "
        f"Health: {health}"
    )
