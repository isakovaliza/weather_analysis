#!/bin/bash
set -e

cd "$(dirname "$0")"

echo "============================================================"
echo "Начинаем тестирование пакета weather_analysis..."
echo "============================================================"

echo ""
echo "--- Тест 1: Загрузка и сохранение данных ---"
weather_analysis.py load --file test_data.csv

echo ""
echo "--- Тест 2: Базовая статистика ---"
weather_analysis.py stats --file test_data.csv

echo ""
echo "--- Тест 3: Экстремальные значения ---"
weather_analysis.py extremes --file test_data.csv

echo ""
echo "--- Тест 4: Выявление трендов ---"
weather_analysis.py trends --file test_data.csv

echo ""
echo "--- Тест 5: Итоговый отчёт ---"
weather_analysis.py report --file test_data.csv

echo ""
echo "============================================================"
echo "Все тесты успешно завершены!"
echo "============================================================"
