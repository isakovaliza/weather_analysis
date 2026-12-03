#!/usr/bin/env python3

TEMP_COL = 'temperature'
HUMIDITY_COL = 'humidity'
PRECIPITATION_COL = 'precipitation'
DATE_COL = 'date'

DEFAULT_TEMP = 0.0
DEFAULT_HUMIDITY = 0.0
DEFAULT_PRECIPITATION = 0.0

WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"
ARCHIVE_API_URL = "https://archive-api.open-meteo.com/v1/archive"

API_VARIABLES = "temperature_2m_max,temperature_2m_min,precipitation_sum,relative_humidity_2m_max"
API_TIMEZONE = "auto"

if __name__ == '__main__':
    pass
