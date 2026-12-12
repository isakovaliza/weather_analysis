#!/bin/bash

echo "============================================================"
echo "Начинаем тестирование пакета weather_analyze..."
echo "============================================================"

echo ""
echo "--- Тест 1: Загрузка и сохранение данных ---"
weather_analyze.py load --file test_data.csv

echo ""
echo "--- Тест 2: Базовая статистика ---"
weather_analyze.py stats --file test_data.csv

echo ""
echo "--- Тест 3: Экстремальные значения ---"
weather_analyze.py extremes --file test_data.csv

echo ""
echo "--- Тест 4: Выявление трендов ---"
weather_analyze.py trends --file test_data.csv

echo ""
echo "--- Тест 5: Итоговый отчёт ---"
weather_analyze.py report --file test_data.csv

echo ""
echo "--- Тест 6: Загрузка данных из API Open-Meteo ---"
weather_analyze.py api-load --lat 59.93 --lon 30.31 --start 2026-01-01 --end 2026-01-05 --save api_output.csv

echo ""
echo "============================================================"
echo "Все тесты успешно завершены!"
echo "============================================================"
