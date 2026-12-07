# Pakistan WeatherWatch

## Project Overview

Pakistan WeatherWatch is an end-to-end weather data
engineering and analysis project designed to extract,
validate, clean, store, analyze and visualize historical
weather data for five major cities of Pakistan.

The project combines a Python-based ETL and EDA pipeline
with a web-based weather dashboard.

## Project Objectives

- Extract real-world weather data using a REST API.
- Configure the API endpoint using environment variables.
- Validate weather records using Pydantic.
- Clean and transform data using Pandas.
- Store processed data in CSV and SQLite.
- Perform exploratory data analysis.
- Visualize historical weather patterns.

## Selected Cities

| City | Country | Records |
|---|---|---:|
| Lahore | Pakistan | 731 |
| Karachi | Pakistan | 731 |
| Islamabad | Pakistan | 731 |
| Peshawar | Pakistan | 731 |
| Quetta | Pakistan | 731 |
| **Total** | | **3655** |

## Dataset Information

- Start Date: January 1, 2024
- End Date: December 31, 2025
- Total Cities: 5
- Total Records: 3655
- Data Frequency: Daily
- Data Source: Open-Meteo Historical Weather API

## Technologies Used

### Data Engineering and Analysis

- Python
- Pandas
- Pydantic
- Requests
- Matplotlib
- SQLite
- Python-dotenv

### Web Dashboard

- Next.js
- React
- TypeScript
- Tailwind CSS

### Development Tools

- Visual Studio Code
- Git
- GitHub

## ETL Pipeline Architecture

    Open-Meteo Weather API
              |
              v
        Data Extraction
              |
              v
      Pydantic Validation
              |
              v
       Pandas Data Cleaning
              |
              v
          CSV Storage
              |
              v
        SQLite Database
              |
              v
    Exploratory Data Analysis
              |
              v
       Data Visualization

## API Integration

The project uses the Open-Meteo Historical Weather API
to retrieve historical weather data.

The API endpoint is stored inside a .env file and loaded
dynamically using the python-dotenv library.

Open-Meteo provides free API access for non-commercial
use without requiring an authentication key.

Official Documentation:

https://open-meteo.com/en/docs/historical-weather-api

## Weather Parameters

- Maximum Temperature
- Minimum Temperature
- Mean Temperature
- Total Precipitation
- Rainfall
- Maximum Wind Speed
- Maximum Wind Gusts

## Project Structure

    Pakistan-Weather-Final/
    |
    |-- Pakistan-WeatherWatch/
    |   |-- data/
    |   |   |-- raw/
    |   |   |-- processed/
    |   |   |-- database/
    |   |
    |   |-- reports/
    |   |   |-- charts/
    |   |
    |   |-- src/
    |   |   |-- extract.py
    |   |   |-- validator.py
    |   |   |-- transform.py
    |   |   |-- load.py
    |   |   |-- eda.py
    |   |   |-- main.py
    |   |
    |   |-- .env.example
    |   |-- requirements.txt
    |   |-- README.md
    |
    |-- src/
    |-- public/
    |-- prisma/
    |-- package.json
    |-- .gitignore
    |-- README.md

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/habibullahimran18/Pakistan-Weather-Final.git
```

### Step 2: Navigate to the Python Project

```bash
cd Pakistan-Weather-Final/Pakistan-WeatherWatch
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a .env file inside the Pakistan-WeatherWatch
directory using .env.example as a template.

Add the following variable:

```env
WEATHER_API_URL=https://archive-api.open-meteo.com/v1/archive
```

### Step 5: Run the Complete Pipeline

```bash
python -m src.main
```

This command performs extraction, validation,
transformation, database loading and exploratory
data analysis.

## Run Individual Modules

### Extract Weather Data

```bash
python -m src.extract
```

### Validate and Transform Data

```bash
python -m src.transform
```

### Load Data into SQLite

```bash
python -m src.load
```

### Perform Exploratory Data Analysis

```bash
python -m src.eda
```

## Data Validation Using Pydantic

The project validates:

- City names
- Date formats
- Numerical data types
- Non-negative precipitation
- Non-negative rainfall
- Non-negative wind speeds
- Minimum and maximum temperature consistency
- Invalid numerical values

Invalid records are rejected before further processing.

## Data Cleaning Using Pandas

The transformation module performs:

- Duplicate removal
- Data type conversion
- Record sorting
- Missing value handling
- Date feature extraction
- CSV generation

## Data Quality Results

| Quality Metric | Result |
|---|---:|
| Extracted Records | 3655 |
| Validated Records | 3655 |
| Invalid Records | 0 |
| Missing Values | 0 |
| Duplicate Records | 0 |
| Records Loaded into SQLite | 3655 |
| Validation Success Rate | 100% |

## Exploratory Data Analysis

The project generates statistical reports and graphs
to understand historical weather patterns.

### Average Temperature by City

| City | Average Temperature |
|---|---:|
| Karachi | 26.70 C |
| Lahore | 23.80 C |
| Peshawar | 22.15 C |
| Islamabad | 21.74 C |
| Quetta | 18.12 C |

### Total Precipitation by City

| City | Precipitation (mm) |
|---|---:|
| Islamabad | 2360.5 |
| Lahore | 1585.6 |
| Peshawar | 1554.8 |
| Karachi | 567.6 |
| Quetta | 487.6 |

## Generated Visualizations

### Average Temperature by City

![Average Temperature](Pakistan-WeatherWatch/reports/charts/average_temperature_by_city.png)

### Monthly Temperature Trends

![Monthly Trends](Pakistan-WeatherWatch/reports/charts/monthly_temperature_trends.png)

### Total Precipitation by City

![Total Precipitation](Pakistan-WeatherWatch/reports/charts/total_precipitation_by_city.png)

### Average Maximum Wind Speed

![Wind Speed](Pakistan-WeatherWatch/reports/charts/average_wind_speed_by_city.png)

## Key Findings

- Karachi recorded the highest average temperature.
- Quetta recorded the lowest average temperature.
- Islamabad received the highest total precipitation.
- Karachi recorded the highest average daily maximum
  wind speed.
- All 3655 extracted weather records passed validation.
- No missing or duplicate records were found.

## Generated Outputs

- Raw JSON weather dataset
- Cleaned CSV dataset
- SQLite database
- Four EDA visualization charts
- Five statistical CSV reports

## Web Dashboard

The project also includes a web-based dashboard designed
to present historical weather information and analytical
visualizations through a user-friendly interface.

## Conclusion

Pakistan WeatherWatch demonstrates a complete data
engineering and analysis workflow, combining real-world
API integration, environment configuration, Pydantic
validation, Pandas transformation, database storage
and data visualization.

## Developed By

**Habibullah Imran**

Registration Number: 2025-AI-344

Department of Artificial Intelligence

University of Engineering and Technology, Lahore

## Acknowledgments

- Open-Meteo
- Python
- Pandas
- Pydantic
- Matplotlib
- Next.js
- GitHub
