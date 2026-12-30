# RoverWatch

**A rover telemetry ingestion, data validation, and health-monitoring platform built with Python, FastAPI, SQLModel, React, and Plotly.**

RoverWatch is a software-first engineering project that models a planetary rover's telemetry and operational health-monitoring workflow.

The platform ingests simulated and NASA-derived rover telemetry, validates incoming records, stores measurements, evaluates component health, and presents operational information through a monitoring dashboard.

It connects software engineering and information systems concepts—including APIs, databases, data pipelines, and visualization—with engineering telemetry such as battery voltage, motor temperature, wheel velocity, and distance traveled.

## Project Objectives

- Build an end-to-end telemetry ingestion pipeline.
- Validate structured sensor data before persistence.
- Organize telemetry into a relational database.
- Monitor component health using configurable thresholds.
- Provide historical telemetry visualization.
- Test API behavior and data-ingestion workflows.

## Key Features

### Telemetry Ingestion

- Python-based telemetry generation and ingestion.
- FastAPI endpoints for telemetry operations.
- Support for simulated and NASA-derived rover datasets.
- Structured sensor records and timestamped measurements.
- Input validation and rejected-record handling.

### Data Management

- Relational data model using SQLModel and SQLAlchemy.
- SQLite persistence.
- Structured rover, sensor, component, and telemetry records.
- Data-source and ingestion-run tracking.
- Historical telemetry retrieval.

### Health Monitoring

- Configurable warning and critical thresholds.
- Component health evaluation.
- Monitoring of battery voltage, motor temperature, wheel velocity, and distance.
- Alert history and operational status.

### Dashboard and Visualization

- React-based monitoring interface.
- Interactive Plotly telemetry charts.
- Historical data visualization.
- Component and sensor monitoring.
- Threshold-based health indicators.

### Automated Testing

- Automated backend tests using pytest.
- API testing with HTTPX.
- Validation and ingestion test coverage.
- Tests for normal readings, invalid records, and threshold behavior.

## System Architecture

```text
          TELEMETRY SOURCES
                  |
        +---------+---------+
        |                   |
        v                   v
  Simulated Data       NASA-Derived Data
        |                   |
        +---------+---------+
                  |
                  v
          FastAPI Backend
                  |
                  v
          Data Validation
                  |
          +-------+-------+
          |               |
          v               v
      Valid Records   Rejected Records
          |
          v
    SQLModel / SQLAlchemy
          |
          v
      SQLite Database
          |
          v
   Health & Threshold Logic
          |
     +----+-----+
     |          |
     v          v
  Alerts    Historical Data
     |          |
     +----+-----+
          |
          v
    React / Plotly
      Dashboard
```

## Performance and Testing

The telemetry ingestion workflow was evaluated with the following measured results:

| Metric | Result |
|---|---:|
| Processing throughput | 110 records/second |
| Validated telemetry records | 616 |
| Automated tests | 31 |

These figures describe the tested project configuration and workload, not a guarantee of performance under every deployment condition.

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Data Modeling | SQLModel, SQLAlchemy |
| Database | SQLite, SQL |
| Frontend | React, TypeScript, Vite |
| Visualization | Plotly |
| Testing | pytest, HTTPX |
| Development | Git, GitHub, Python virtual environments |

## Running Locally

### Prerequisites

- Python 3
- pip
- Git
- Node.js and npm for the frontend

### 1. Clone the repository

```bash
git clone https://github.com/Vikas-Krishna1/roverwatch.git
cd roverwatch
```

### 2. Create a project-specific Python environment

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install backend dependencies

Install the Python packages required by the backend, including FastAPI, Uvicorn, SQLModel, and the project's other dependencies.

### 4. Start the backend API

From the repository root:

```bash
uvicorn app.main:app --app-dir backend --reload
```

The API root and health endpoints are:

```text
http://127.0.0.1:8000/
http://127.0.0.1:8000/health
```

FastAPI interactive documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Run automated tests

From the repository root, with the project environment activated:

```bash
pytest
```

### 6. Start the frontend

Install the frontend dependencies and run the development script defined in the frontend package configuration.

## Project Scope

RoverWatch is a software-first telemetry and health-monitoring project. It uses simulated data and NASA-derived datasets to demonstrate data ingestion, validation, persistence, and visualization.

It does not currently represent a physical rover deployment or autonomous navigation system.

## Future Development

Potential extensions include:

- Physical sensor and microcontroller integration.
- Expanded telemetry ingestion and replay.
- Additional component health models.
- More advanced anomaly detection.
- Improved alert prioritization.
- Deployment and monitoring infrastructure.
- Expanded integration and performance testing.

## Engineering Focus

RoverWatch demonstrates practical experience with:

- Telemetry ingestion and data engineering.
- REST API design and implementation.
- Relational database modeling.
- Data validation and persistence.
- Engineering health monitoring.
- Interactive data visualization.
- Automated API and integration testing.

## Author

**Vikas Krishna**

Information Systems student at Stony Brook University.

GitHub: [Vikas-Krishna1](https://github.com/Vikas-Krishna1)

Repository: [RoverWatch](https://github.com/Vikas-Krishna1/roverwatch)
