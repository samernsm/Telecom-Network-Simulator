import csv
from pathlib import Path


class CSVExporter:

    def export_alarms(self, alarms, output_path="output/alarms.csv"):
        output_file = Path(output_path)

        # Create output directory if it doesn't exist
        output_file.parent.mkdir(parents=True, exist_ok=True)

        fieldnames = [
            "station_id",
            "alarm_type",
            "severity",
            "description",
            "metric_value",
            "threshold",
        ]

        with output_file.open(
            mode="w",
            newline="",
            encoding="utf-8-sig",
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames,
            )

            writer.writeheader()

            for alarm in alarms:
                writer.writerow(alarm.to_dict())

        return output_file