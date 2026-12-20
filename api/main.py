
from fastapi import FastAPI
from simulator.network_generator import NetworkSimulator
from app.models.station_schema import StationResponse
from fastapi import HTTPException
from app.services.alarm_engine import AlarmEngine
from app.models.alarm_schema import AlarmResponse
from simulator.fault_injector import FaultInjector
from app.services.network_report import NetworkReport

app = FastAPI(
    title="Telecom Network Simulator API",
    description="REST API for telecom network monitoring and alarm management",
    version="1.0.0"
)

# Create network simulator
simulator = NetworkSimulator(number_of_stations=10, seed=42)

# Generate network stations
stations = simulator.generate_stations()

# Inject network faults
FaultInjector.station_down(stations[1])
FaultInjector.high_latency(stations[3])
FaultInjector.high_packet_loss(stations[5])
FaultInjector.high_cpu(stations[7])


alarm_engine = AlarmEngine()
alarms = alarm_engine.analyze_network(stations)

network_report = NetworkReport()

network_summary = network_report.generate_summary(
    stations,
    alarms
)

@app.get("/")
def home():
    return {
        "message": "Telecom Network Simulator API is running",
        "status": "online"
    }


@app.get("/stations", response_model=list[StationResponse])
def get_stations():
    return stations






@app.get("/stations/{station_id}", response_model=StationResponse)
def get_station(station_id: str):

    for station in stations:
        if station.station_id == station_id:
            return station

    raise HTTPException(
        status_code=404,
        detail="Station not found"
    )


@app.get("/alarms", response_model=list[AlarmResponse])
def get_alarms():
    return alarms



@app.get("/health")
def get_network_health():
    return network_summary
