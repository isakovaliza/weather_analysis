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

    analysis_weather.py --help

Основные команды программы:

- Загрузить данные из CSV-файла и сохранить их:
  `analysis_weather.py load --file weather.csv`

- Подсчитать базовую статистику (средняя температура, влажность, осадки):
  `analysis_weather.py stats --file weather.csv`

- Найти экстремальные значения (максимумы и минимумы):
  `analysis_weather.py extremes --file weather.csv`

- Выявить тренды изменения погоды:
  `analysis_weather.py trends --file weather.csv`

- Сформировать итоговый отчёт:
  `analysis_weather.py report --file weather.csv`

## Author

Исакова Елизавета
