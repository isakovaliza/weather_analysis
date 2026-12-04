#!/bin/bash
set -e

echo "============================================================"
echo "Начинаем тестирование пакета weather_analysis..."
echo "============================================================"

echo ""
echo "--- Тест 1: Загрузка и сохранение данных ---"
analysis_weather.py load --file tests/test_data.csv

echo ""
echo "--- Тест 2: Базовая статистика ---"
analysis_weather.py stats --file tests/test_data.csv

echo ""
echo "--- Тест 3: Экстремальные значения ---"
analysis_weather.py extremes --file tests/test_data.csv

echo ""
echo "--- Тест 4: Выявление трендов ---"
analysis_weather.py trends --file tests/test_data.csv

echo ""
echo "--- Тест 5: Итоговый отчёт ---"
analysis_weather.py report --file tests/test_data.csv

echo ""
echo "============================================================"
echo "Все тесты успешно завершены!"
echo "============================================================"
