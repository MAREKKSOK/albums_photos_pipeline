# Albums Photos Pipeline

Data Engineering pipeline that extracts albums and photos data from the JSONPlaceholder API, transforms it with Python, loads it into PostgreSQL, builds analytical models with dbt, and orchestrates the workflow using Apache Airflow.

## Architecture

JSONPlaceholder API  
→ Python Extract  
→ Raw JSON  
→ Python Transform  
→ Processed CSV  
→ PostgreSQL  
→ dbt Staging  
→ dbt Marts  
→ dbt Tests  
→ Apache Airflow  

## Technologies

- Python
- Pandas
- PostgreSQL
- psycopg2
- dbt
- Apache Airflow
- Docker
- GitHub

## API Endpoints

- albums
- photos

## Project Structure

- scripts - extract, transform and load scripts
- data/raw - raw JSON files
- data/processed - processed CSV files
- dbt_project - dbt models, sources and tests
- dags - Airflow DAG
- logs - pipeline logs

## Database Tables

Raw tables:

- raw_albums
- raw_photos

dbt staging models:

- stg_albums
- stg_photos

dbt mart models:

- top_5_user_albums
- top_5_user_photos
- top_5_album_photos

## Features

- REST API extraction
- JSON to CSV transformation
- Bulk loading to PostgreSQL
- UPSERT with ON CONFLICT
- Change detection with IS DISTINCT FROM
- dbt staging and mart models
- dbt data quality tests
- Airflow orchestration
- Dockerized PostgreSQL environment

## Status

Completed.