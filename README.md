# Weather Analysis

Консольная утилита на Python для анализа погодных данных: загрузка и сохранение
данных, расчет статистики, поиск экстремальных значений, выявление трендов и
формирование отчётов. Проект оформлен как устанавливаемый пакет и использует
командную строку на базе библиотеки argparse.

## Requirements:

- Python (версия 3.6 и выше)
- Встроенные библиотеки: argparse, csv

## Installation:

Для установки пакета выполните команду в корневой папке проекта:

    pip install .

## Usage

Чтобы запустить программу и посмотреть доступные команды, используйте:

    weather_analyze.py --help

Основные команды программы:

- Загрузить данные из CSV-файла и сохранить их:
  `weather_analyze.py load --file weather.csv`

- Загрузить данные из API Open-Meteo за указанный период и сохранить в файл:
  `weather_analyze.py api-load --lat 59.93 --lon 30.31 --start 2026-01-01 --end 2026-01-05 --save api_output.csv`

- Подсчитать базовую статистику (средняя температура, влажность, осадки):
  `weather_analyze.py stats --file weather.csv`

- Найти экстремальные значения (максимумы и минимумы):
  `weather_analyze.py extremes --file weather.csv`

- Выявить тренды изменения погоды:
  `weather_analyze.py trends --file weather.csv`

- Сформировать итоговый отчёт:
  `weather_analyze.py report --file weather.csv`

## Author

Исакова Елизавета
