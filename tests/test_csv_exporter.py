import csv

from app.services.csv_exporter import CSVExporter
from app.models.alarm import Alarm, AlarmType, AlarmSeverity


def test_export_alarms_to_csv(tmp_path):

    alarms = [
        Alarm(
            station_id="BS-002",
            alarm_type=AlarmType.STATION_DOWN,
            severity=AlarmSeverity.CRITICAL,
            description="Network station is down",
            metric_value="DOWN",
            threshold="ACTIVE",
        ),
        Alarm(
            station_id="BS-004",
            alarm_type=AlarmType.HIGH_LATENCY,
            severity=AlarmSeverity.MAJOR,
            description="Latency exceeded the threshold",
            metric_value=250,
            threshold=100.0,
        ),
    ]

    output_path = tmp_path / "reports" / "alarms.csv"

    exporter = CSVExporter()
    exported_file = exporter.export_alarms(alarms, output_path)

    assert exported_file.exists()
    assert exported_file == output_path

    with exported_file.open(
        mode="r",
        newline="",
        encoding="utf-8-sig",
    ) as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert len(rows) == 2

    assert rows[0]["station_id"] == "BS-002"
    assert rows[0]["alarm_type"] == "STATION_DOWN"
    assert rows[0]["severity"] == "CRITICAL"

    assert rows[1]["station_id"] == "BS-004"
    assert rows[1]["alarm_type"] == "HIGH_LATENCY"
    assert rows[1]["metric_value"] == "250"
    assert rows[1]["threshold"] == "100.0"


def test_export_empty_alarms(tmp_path):

    output_path = tmp_path / "empty_alarms.csv"

    exporter = CSVExporter()
    exported_file = exporter.export_alarms([], output_path)

    assert exported_file.exists()

    with exported_file.open(
        mode="r",
        newline="",
        encoding="utf-8-sig",
    ) as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    assert rows == []
    assert reader.fieldnames == [
        "station_id",
        "alarm_type",
        "severity",
        "description",
        "metric_value",
        "threshold",
    ]