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

    python bin/analysis.py --help

Основные команды программы:

- Загрузить данные из CSV-файла и сохранить их:
  `python bin/analysis.py load --file weather.csv`

- Подсчитать базовую статистику (средняя температура, влажность, осадки):
  `python bin/analysis.py stats --file weather.csv`

- Найти экстремальные значения (максимумы и минимумы):
  `python bin/analysis.py extremes --file weather.csv`

- Выявить тренды изменения погоды:
  `python bin/analysis.py trends --file weather.csv`

- Сформировать итоговый отчёт:
  `python bin/analysis.py report --file weather.csv`

## Author

Исакова Елизавета
