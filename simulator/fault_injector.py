
from app.models.network_station import NetworkStatus


class FaultInjector:

    @staticmethod
    def station_down(station):
        station.status = NetworkStatus.DOWN

    @staticmethod
    def high_latency(station, latency=250):
        station.latency_ms = latency

    @staticmethod
    def high_packet_loss(station, packet_loss=15):
        station.packet_loss = packet_loss

    @staticmethod
    def high_cpu(station, cpu_usage=98):
        station.cpu_usage = cpu_usage

    @staticmethod
    def low_signal(station, signal=-115):
        station.signal_strength = signal
