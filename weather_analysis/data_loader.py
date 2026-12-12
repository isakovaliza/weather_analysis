#!/usr/bin/env python3

import csv
import json
import urllib.request
import urllib.error
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import quote

from .weather_day import WeatherDay
from .constants import *


def load_data(file_path):
    """
    Загружает погодные данные из CSV-файла.

    :param file_path: Путь к CSV-файлу
    :return: Список объектов WeatherDay
    """
    weather_data = []
    path = Path(file_path)
    if not path.exists() and (Path("tests") / path).exists():
        path = Path("tests") / path

    try:
        with open(path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                day = WeatherDay(
                    date=row[DATE_COL],
                    temperature=float(row[TEMP_COL]),
                    humidity=float(row[HUMIDITY_COL]),
                    precipitation=float(row[PRECIPITATION_COL]),
                )
                weather_data.append(day)
    except FileNotFoundError:
        print(f"Ошибка: файл {file_path} не найден")
    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")

    return weather_data


def load_from_api(latitude, longitude, start_date, end_date):
    """
    Загружает погодные данные из бесплатного API Open-Meteo (прогноз или архив).

    :param latitude: Широта местоположения
    :param longitude: Долгота местоположения
    :param start_date: Начальная дата в формате YYYY-MM-DD
    :param end_date: Конечная дата в формате YYYY-MM-DD
    :return: Список объектов WeatherDay
    """
    weather_data = []

    try:
        start_dt = datetime.strptime(start_date, "%Y-%m-%d").date()
        is_historical = start_dt < (datetime.now().date() - timedelta(days=7))
        base_url = ARCHIVE_API_URL if is_historical else WEATHER_API_URL

        url = (
            f"{base_url}"
            f"?latitude={latitude}"
            f"&longitude={longitude}"
            f"&start_date={start_date}"
            f"&end_date={end_date}"
            f"&daily={API_VARIABLES}"
            f"&timezone={API_TIMEZONE}"
        )

        print(f"Загрузка данных из API: {url}")

        encoded_url = quote(url, safe=":/?&=,")
        request = urllib.request.Request(encoded_url)
        with urllib.request.urlopen(request) as response:
            data = json.loads(response.read().decode("utf-8"))

        daily = data.get("daily", {})
        dates = daily.get("time", [])
        temp_max = daily.get("temperature_2m_max", [])
        temp_min = daily.get("temperature_2m_min", [])
        precipitation = daily.get("precipitation_sum", [])
        humidity = daily.get("relative_humidity_2m_max", [])

        for i in range(len(dates)):
            if temp_max[i] is not None and temp_min[i] is not None:
                avg_temp = round((temp_max[i] + temp_min[i]) / 2, 2)
            else:
                avg_temp = DEFAULT_TEMP

            hum = round(humidity[i], 2) if humidity[i] is not None else DEFAULT_HUMIDITY
            prec = round(precipitation[i], 2) if precipitation[i] is not None else DEFAULT_PRECIPITATION

            day = WeatherDay(
                date=dates[i],
                temperature=avg_temp,
                humidity=hum,
                precipitation=prec,
            )
            weather_data.append(day)

        print(f"Успешно загружено {len(weather_data)} дней из API")

    except urllib.error.HTTPError as e:
        details = e.read().decode("utf-8", errors="replace")
        print(f"Ошибка HTTP {e.code} при обращении к API: {details}")
    except urllib.error.URLError as e:
        print(f"Ошибка сети при обращении к API: {e}")
    except json.JSONDecodeError as e:
        print(f"Ошибка при разборе JSON от API: {e}")
    except Exception as e:
        print(f"Ошибка при загрузке данных из API: {e}")

    return weather_data


def save_data(weather_data, file_path):
    """
    Сохраняет погодные данные в CSV-файл.

    :param weather_data: Список объектов WeatherDay
    :param file_path: Путь для сохранения CSV-файла
    """
    path = Path(file_path)
    if path.parent == Path(".") and Path("tests").is_dir():
        path = Path("tests") / path

    try:
        with open(path, 'w', encoding='utf-8', newline='') as file:
            fieldnames = [DATE_COL, TEMP_COL, HUMIDITY_COL, PRECIPITATION_COL]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            for day in weather_data:
                writer.writerow({DATE_COL: day.date,
                                 TEMP_COL: day.temperature,
                                 HUMIDITY_COL: day.humidity,
                                 PRECIPITATION_COL: day.precipitation})
        print(f"Данные успешно сохранены в {path}")
    except Exception as e:
        print(f"Ошибка при сохранении данных: {e}")


if __name__ == '__main__':
    pass
