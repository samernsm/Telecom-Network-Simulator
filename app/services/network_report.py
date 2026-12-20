from app.models.alarm import AlarmSeverity


class NetworkReport:

    def generate_summary(self, stations, alarms):

        total_stations = len(stations)

        healthy_stations = sum(
            1 for station in stations if station.is_healthy()
        )

        unhealthy_stations = total_stations - healthy_stations

        health_rate = (
            (healthy_stations / total_stations) * 100
            if total_stations > 0
            else 0
        )

        critical_alarms = sum(
            1 for alarm in alarms
            if alarm.severity == AlarmSeverity.CRITICAL
        )

        major_alarms = sum(
            1 for alarm in alarms
            if alarm.severity == AlarmSeverity.MAJOR
        )

        minor_alarms = sum(
            1 for alarm in alarms
            if alarm.severity == AlarmSeverity.MINOR
        )

        return {
            "total_stations": total_stations,
            "healthy_stations": healthy_stations,
            "unhealthy_stations": unhealthy_stations,
            "health_rate": round(health_rate, 2),
            "total_alarms": len(alarms),
            "critical_alarms": critical_alarms,
            "major_alarms": major_alarms,
            "minor_alarms": minor_alarms,
        }