# 🚲 CityBikes End-to-End ETL Pipeline

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Transformation-150458?logo=pandas&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-4169E1?logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-Database%20Toolkit-D71F00?logo=sqlalchemy&logoColor=white)

An end-to-end **Extract, Transform, Load (ETL) data engineering project** that collects bike-sharing data from the [CityBikes API](https://api.citybik.es/v2), transforms the JSON responses into structured datasets using Python and pandas, and loads them into a PostgreSQL database for analysis.

## 📌 Project Overview

Bike-sharing systems around the world publish data about their networks, docking stations and vehicles. This pipeline collects that data, reshapes it into tables and stores it in PostgreSQL.

Station and vehicle data are collected for the `divvy` network (Chicago) by default.

### Project Objectives

- Extract data from a REST API.
- Flatten nested JSON fields into tabular datasets.
- Select and rename columns using pandas.
- Load processed datasets into PostgreSQL.
- Separate pipeline responsibilities into reusable Python modules.
- Manage database credentials using environment variables.

## 🏗️ Pipeline Architecture

```mermaid
flowchart LR
    A[CityBikes API] --> B[Extract]
    B --> C[Pandas DataFrames]
    C --> D[Transform]
    D --> E[Load]
    E --> F[(PostgreSQL)]
    F --> G[SQL Queries and Analysis]
```

### Pipeline Workflow

**1. Extract**

Retrieves three datasets from the API:

- Bike-sharing networks
- Stations
- Vehicles

**2. Transform**

- Extracts city and country from the nested location field.
- Joins list values (company, vehicle kind) into comma-separated text.
- Selects and renames relevant columns.
- Skips vehicle transformation when no vehicle data is available.

**3. Load**

Uses SQLAlchemy to load the DataFrames into PostgreSQL tables.

**4. Analyze**

Explore the loaded data with SQL.

## ✨ Key Features

| Feature | Description |
|---|---|
| REST API Integration | Extracts data from the CityBikes API. |
| Data Transformation | Flattens and structures data using pandas. |
| HTTP Error Handling | Raises an error on failed requests, with a 30-second timeout. |
| Secure Configuration | Reads database credentials from environment variables. |
| Modular Architecture | Separates extraction, transformation and loading logic. |

## 🗃️ Data Model

### 1. Networks

| Column | Description |
|---|---|
| network_id | Network identifier |
| network_name | Network name |
| company | Operating company or companies |
| city | City |
| country | Country code |

### 2. Stations

| Column | Description |
|---|---|
| station_id | Station identifier |
| station_name | Station name |
| station_latitude | Latitude |
| station_longitude | Longitude |
| station_timestamp | Time of the station reading |
| free_bikes_available_at_station | Number of available bikes |
| empty_space_in_station | Number of empty slots |

### 3. Vehicles

| Column | Description |
|---|---|
| vehicle_id | Vehicle identifier |
| vehicle_kind | Type of vehicle |
| vehicle_latitude | Latitude |
| vehicle_longitude | Longitude |
| vehicle_timestamp | Time of the vehicle reading |

The tables are currently independent: stations and vehicles do not store a `network_id`.

## 📁 Project Structure

```text
citybikes_end_to_end_etl_pipeline/
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `extract.py` | Retrieves data from the API. |
| `transform.py` | Structures the extracted data. |
| `load.py` | Loads data into PostgreSQL. |
| `main.py` | Runs the ETL pipeline. |
| `.env.example` | Template for database configuration. |
| `requirements.txt` | Lists Python dependencies. |

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| pandas | Data transformation |
| Requests | API communication |
| PostgreSQL | Data storage |
| SQLAlchemy | Database connection and loading |
| python-dotenv | Environment variable management |

## 🚀 Getting Started

### Prerequisites

- Python 3
- PostgreSQL
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/Silo3-D/citybikes-end-to-end-etl-pipeline.git
cd citybikes_end_to_end_etl_pipeline
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Database

Create an empty PostgreSQL database, then copy `.env.example` to `.env` and add your credentials:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=citybikes_db
DB_USER=your_username
DB_PASSWORD=your_password
```

**Security note:** Never commit your `.env` file.

### 5. Run the Pipeline

```bash
python main.py
```

## 🔍 Example SQL Queries

### 1. Countries with the Most Networks

```sql
SELECT country, COUNT(*) AS total_networks
FROM networks
GROUP BY country
ORDER BY total_networks DESC
LIMIT 10;
```

### 2. Stations with the Most Available Bikes

```sql
SELECT station_name, free_bikes_available_at_station
FROM stations
ORDER BY free_bikes_available_at_station DESC NULLS LAST
LIMIT 5;
```

### 3. Vehicles by Type

```sql
SELECT vehicle_kind, COUNT(*) AS total_vehicles
FROM vehicles
GROUP BY vehicle_kind
ORDER BY total_vehicles DESC;
```

## 🔐 Data Quality and Security

- Keeps database credentials out of the source code.
- Stops on failed API requests.
- Handles missing station or vehicle lists during extraction.

## 🛣️ Future Improvements

- [ ] Add `network_id` to stations and vehicles.
- [ ] Add logging and API retries.
- [ ] Add data validation and unit tests.
- [ ] Replace full table refreshes with incremental loading.
- [ ] Schedule runs with Apache Airflow.
- [ ] Containerize with Docker.

## 📌 Project Status

**Current status:** Initial ETL implementation. Tables are replaced on each run, so no history is kept.

## 👨‍💻 Author

**Mahmud Ibrahim M**

Cloud (AWS) | Data Engineer

[GitHub](https://github.com/Silo3-D)
