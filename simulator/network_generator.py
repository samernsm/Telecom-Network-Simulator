
import random

from app.models.network_station import (
    NetworkStation,
    NetworkStatus,
    Technology
)


class NetworkSimulator:

    def __init__(self, number_of_stations=10, seed=42):
        self.number_of_stations = number_of_stations
        self.random = random.Random(seed)
        self.stations = []

    def generate_stations(self):
        self.stations = []

        for i in range(1, self.number_of_stations + 1):
            technology = self.random.choice(
                [Technology.LTE, Technology.FIVE_G]
            )

            station = NetworkStation(
                station_id=f"BS-{i:03d}",
                name=f"Base Station {i}",
                technology=technology,
                latency_ms=round(self.random.uniform(10, 80), 2),
                packet_loss=round(self.random.uniform(0, 1.5), 2),
                cpu_usage=round(self.random.uniform(10, 70), 2),
                memory_usage=round(self.random.uniform(20, 75), 2),
                signal_strength=round(self.random.uniform(-90, -60), 2)
            )

            self.stations.append(station)

        return self.stations

    def get_stations(self):
        return self.stations
