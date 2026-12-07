# Pakistan WeatherWatch

## Project Overview

Pakistan WeatherWatch is a Python-based ETL and EDA project
that extracts, validates, cleans, stores and analyzes
historical weather data for five major cities of Pakistan.

## Selected Cities

- Lahore
- Karachi
- Islamabad
- Peshawar
- Quetta

## Dataset Information

- Start Date: 2024-01-01
- End Date: 2025-12-31
- Total Cities: 5
- Records per City: 731
- Total Records: 3655

## API Source

This project uses the Open-Meteo Historical Weather API.

Open-Meteo provides free historical weather data for
non-commercial use without requiring an API key.

The API endpoint is stored in a .env file and loaded
dynamically using the python-dotenv library.

Official API documentation:

https://open-meteo.com/en/docs/historical-weather-api

## Technologies Used

- Python
- Requests
- Pandas
- Pydantic
- Matplotlib
- SQLite
- Python-dotenv
- Open-Meteo API
- Git and GitHub

## Project Structure

    Pakistan-WeatherWatch/
        data/
            raw/
            processed/
            database/
        reports/
            charts/
        src/
            extract.py
            validator.py
            transform.py
            load.py
            eda.py
            main.py
        .env
        .env.example
        requirements.txt
        README.md

## Installation

Install all required Python libraries:

```bash
python -m pip install -r requirements.txt
```

## Environment Configuration

Create a .env file in the project root using
.env.example as a template.

Add the following environment variable:

```env
WEATHER_API_URL=https://archive-api.open-meteo.com/v1/archive
```

The API URL is retrieved dynamically using os.getenv().

Open-Meteo does not require an authentication key
for its free non-commercial endpoint.

## ETL Pipeline

1. Extract historical weather data from Open-Meteo.
2. Validate weather records using Pydantic.
3. Clean and transform data using pandas.
4. Export the cleaned dataset to CSV.
5. Load the processed data into SQLite.
6. Perform exploratory data analysis.

## Data Extraction

The extraction module retrieves historical weather data
for all five cities in a single execution.

```bash
python -m src.extract
```

The extracted data contains:

- Maximum temperature
- Minimum temperature
- Mean temperature
- Total precipitation
- Rainfall
- Maximum wind speed
- Maximum wind gusts

The raw dataset is saved to:

data/raw/weather_raw.json

## Data Validation

Pydantic is used to validate each weather record.

Validation includes:

- Valid city names
- Valid date formats
- Correct numerical data types
- Non-negative precipitation
- Non-negative rainfall
- Non-negative wind speeds
- Minimum and maximum temperature consistency
- Rejection of infinite and NaN numerical values

Invalid records are rejected before further processing.

## Data Cleaning

Pandas is used for:

- Removing duplicate records
- Converting data types
- Sorting weather records
- Handling missing measurements
- Extracting year, month and day
- Exporting the cleaned dataset to CSV

Run the transformation module:

```bash
python -m src.transform
```

The cleaned dataset is saved to:

data/processed/weather_clean.csv

## Database Storage

The cleaned weather data is loaded into an SQLite database.

```bash
python -m src.load
```

Database location:

data/database/weather.db

## Exploratory Data Analysis

The project uses pandas and Matplotlib to analyze
and visualize weather patterns.

```bash
python -m src.eda
```

The analysis includes:

- Average temperature comparison
- Monthly temperature trends
- Total precipitation comparison
- Average maximum wind speed comparison
- Descriptive statistics
- Missing values analysis
- Duplicate records detection
- Invalid temperature detection

## Generated Charts

- average_temperature_by_city.png
- monthly_temperature_trends.png
- total_precipitation_by_city.png
- average_wind_speed_by_city.png

Charts are saved in:

reports/charts/

## Generated Statistical Reports

- average_temperature_by_city.csv
- average_wind_speed_by_city.csv
- city_weather_statistics.csv
- data_quality_report.csv
- total_precipitation_by_city.csv

Reports are saved in:

reports/

## Run Complete Project

From the Pakistan-WeatherWatch directory, run:

```bash
python -m src.main
```

This is the intended entry point for executing
the complete ETL and EDA pipeline.

## Environment and Security

The API endpoint is configured through the .env file.

The .gitignore file prevents private environment files,
Python cache files and virtual environments from being
accidentally uploaded to GitHub.

The .env.example file provides a public environment
configuration template.

## Project Objective

The objective of this project is to demonstrate a complete
weather data engineering and analysis pipeline using Python,
REST API integration, environment configuration, Pydantic
validation, pandas data cleaning, SQLite database storage
and Matplotlib data visualization.