# 🏋️ Fitness Analytics Pipeline

## Overview
End-to-end data engineering pipeline that processes Fitbit fitness tracker data.
Extracts raw CSV data, transforms it using PySpark, and loads it into Parquet format,
orchestrated by Apache Airflow.

## Architecture
```
CSV Data → PySpark Extract → Transform → Parquet → Airflow DAG
```

## Tech Stack
- **PySpark** — data processing
- **Apache Airflow** — pipeline orchestration
- **Docker** — containerization
- **Parquet** — columnar storage format
- **Python** — scripting

## Project Structure
```
fitness-pipeline/
├── dags/                  # Airflow DAGs
├── extractors/            # Data extraction
├── transformers/          # Data transformation
├── loaders/               # Data loading
├── config/                # Spark session config
├── data/                  # Raw CSV & Parquet output
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Setup
```bash
git clone <repo>
cd fitness-pipeline
docker compose up airflow-init --build
docker compose up webserver scheduler -d
```

## Dataset
[Fitbit Fitness Tracker Data](https://www.kaggle.com/datasets/arashnic/fitbit) —
30 users, 2 months of activity, sleep, calories and weight data.
