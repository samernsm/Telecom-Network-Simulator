
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_get_stations():
    response = client.get("/stations")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 10
    assert data[0]["station_id"] == "BS-001"


def test_station_response_structure():
    response = client.get("/stations")

    station = response.json()[0]

    expected_fields = [
        "station_id",
        "name",
        "technology",
        "status",
        "latency_ms",
        "packet_loss",
        "cpu_usage",
        "memory_usage",
        "signal_strength",
    ]

    assert list(station.keys()) == expected_fields



def test_all_stations_have_valid_data():
    response = client.get("/stations")

    assert response.status_code == 200

    stations = response.json()

    for station in stations:
        assert station["station_id"].startswith("BS-")
        assert station["technology"] in ["LTE", "5G"]
        assert station["status"] in ["ACTIVE", "DOWN", "DEGRADED"]

        assert isinstance(station["latency_ms"], (int, float))
        assert isinstance(station["packet_loss"], (int, float))
        assert isinstance(station["cpu_usage"], (int, float))
        assert isinstance(station["memory_usage"], (int, float))
        assert isinstance(station["signal_strength"], (int, float))





def test_get_station_by_id():
    response = client.get("/stations/BS-001")

    assert response.status_code == 200
    assert response.json()["station_id"] == "BS-001"


def test_get_nonexistent_station():
    response = client.get("/stations/BS-999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Station not found"




import pytest


@pytest.mark.parametrize(
    "station_id",
    [
        "BS-001",
        "BS-002",
        "BS-005",
        "BS-010",
    ],
)
def test_get_multiple_stations(station_id):
    response = client.get(f"/stations/{station_id}")

    assert response.status_code == 200
    assert response.json()["station_id"] == station_id




def test_get_alarms():
    response = client.get("/alarms")

    assert response.status_code == 200

    alarms = response.json()

    assert len(alarms) == 4



def test_alarm_types_and_severity():
    response = client.get("/alarms")

    alarms = response.json()

    expected_alarms = {
        "BS-002": ("STATION_DOWN", "CRITICAL"),
        "BS-004": ("HIGH_LATENCY", "MAJOR"),
        "BS-006": ("HIGH_PACKET_LOSS", "MAJOR"),
        "BS-008": ("HIGH_CPU", "MAJOR"),
    }

    for alarm in alarms:
        station_id = alarm["station_id"]

        expected_type, expected_severity = expected_alarms[station_id]

        assert alarm["alarm_type"] == expected_type
        assert alarm["severity"] == expected_severity



def test_network_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["total_stations"] == 10
    assert data["healthy_stations"] == 6
    assert data["unhealthy_stations"] == 4
    assert data["health_rate"] == 60.0

    assert data["total_alarms"] == 4
    assert data["critical_alarms"] == 1
    assert data["major_alarms"] == 3
    assert data["minor_alarms"] == 0




def test_network_health_response_structure():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    expected_fields = [
        "total_stations",
        "healthy_stations",
        "unhealthy_stations",
        "health_rate",
        "total_alarms",
        "critical_alarms",
        "major_alarms",
        "minor_alarms",
    ]

    assert set(data.keys()) == set(expected_fields)

    for field in expected_fields:
        assert isinstance(data[field], (int, float))
