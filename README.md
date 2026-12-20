# Telecom Network Simulator

![CI](https://github.com/samernsm/Telecom-Network-Simulator/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Coverage](https://img.shields.io/badge/Coverage-96.89%25-brightgreen)

A Python-based Telecom Network Monitoring and Automation Platform designed to simulate network stations, inject faults, detect alarms, monitor network health, and expose monitoring data through a REST API.

## Project Overview

This project simulates a telecom network environment containing multiple LTE and 5G base stations.

It monitors network KPIs, detects abnormal conditions, generates alarms with different severity levels, and provides network health reports.

The platform also exposes REST API endpoints using FastAPI and includes automated tests using Pytest.

## Key Features

- Network station simulation (LTE and 5G).
- Network fault injection.
- KPI monitoring and threshold validation.
- Automated alarm detection and severity classification.
- Network health reporting.
- CSV alarm report generation.
- Application logging.
- REST API using FastAPI.
- API automation testing using Pytest.
- HTML test reporting.
- Automated CI pipeline using GitHub Actions.
- Code coverage measurement and validation.

## Technology Stack

- Python 3.12
- FastAPI
- Uvicorn
- Pytest
- pytest-cov
- Pydantic
- HTTPX
- Python Logging
- CSV
- Git and GitHub
- GitHub Actions

## CI/CD & Code Coverage

This project uses GitHub Actions for Continuous Integration.

Every push or pull request to the `main` branch automatically triggers:

- Python environment setup.
- Dependency installation.
- Automated test execution.
- Code coverage measurement.
- Minimum code coverage validation (95%).

### Latest Test Results

| Metric | Result |
|---|---:|
| Total Tests | 41 |
| Passed | 41 |
| Failed | 0 |
| Code Coverage | 96.89% |
| Minimum Required Coverage | 95% |

Coverage is measured using `pytest-cov`.

## Project Structure

```text
Telecom-Network-Simulator/
├── api/
│   └── main.py
├── app/
│   ├── models/
│   ├── services/
│   ├── config.py
│   └── logger.py
├── simulator/
│   ├── network_generator.py
│   └── fault_injector.py
├── tests/
│   ├── test_alarm_engine.py
│   ├── test_api.py
│   ├── test_csv_exporter.py
│   ├── test_network_health.py
│   └── test_network_report.py
├── reports/
├── requirements.txt
├── pytest.ini
└── run_network_report.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/samernsm/Telecom-Network-Simulator.git
cd Telecom-Network-Simulator
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment:

Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the REST API:

```bash
python -m uvicorn api.main:app --reload
```

API base URL:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API status |
| GET | `/stations` | Retrieve all network stations |
| GET | `/stations/{station_id}` | Retrieve a specific station |
| GET | `/alarms` | Retrieve detected network alarms |
| GET | `/health` | Retrieve network health summary |

## Automated Testing

Run the complete test suite:

```bash
python -m pytest -v
```

Run API tests only:

```bash
python -m pytest tests/test_api.py -v
```

Measure code coverage:

```bash
python -m pytest --cov=app --cov=api --cov=simulator --cov-report=term-missing
```

Run tests with a minimum coverage requirement of 95%:

```bash
python -m pytest --cov=app --cov=api --cov=simulator --cov-report=term-missing --cov-fail-under=95
```

Generate an HTML test report:

```bash
python -m pytest -v --html=reports/full_test_report.html --self-contained-html
```

## Test Results

Latest successful test execution:

- Total automated tests: 41
- Passed: 41
- Failed: 0
- Code coverage: 96.89%
- Minimum coverage requirement: 95%

All tests passed locally and through GitHub Actions.

## Example Network Monitoring Results

The simulator supports testing network conditions such as:

- Station downtime.
- High latency.
- High packet loss.
- High CPU utilization.
- High memory utilization.
- Low signal strength.

Alarms are classified into:

- CRITICAL
- MAJOR
- MINOR

## Project Goals

This project demonstrates practical skills in:

- Python software development.
- Test automation.
- REST API testing.
- Backend development.
- Network monitoring concepts.
- Automated validation and reporting.
- Code coverage analysis.
- CI/CD pipeline implementation.
- Logging and troubleshooting.

## Author

**Samer Nabil**

GitHub: https://github.com/samernsm