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

    weather_analysis.py --help

Основные команды программы:

- Загрузить данные из CSV-файла и сохранить их:
  `weather_analysis.py load --file weather.csv`

- Подсчитать базовую статистику (средняя температура, влажность, осадки):
  `weather_analysis.py stats --file weather.csv`

- Найти экстремальные значения (максимумы и минимумы):
  `weather_analysis.py extremes --file weather.csv`

- Выявить тренды изменения погоды:
  `weather_analysis.py trends --file weather.csv`

- Сформировать итоговый отчёт:
  `weather_analysis.py report --file weather.csv`

## Author

Исакова Елизавета
