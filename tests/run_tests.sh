#!/usr/bin/env bash
set -e

echo "============================================================"
echo "Начинаем тестирование пакета weather_analysis..."
echo "============================================================"

echo ""
echo "--- Тест 1: Загрузка и сохранение данных ---"
python bin/analysis.py load --file tests/test_data.csv

echo ""
echo "--- Тест 2: Базовая статистика ---"
python bin/analysis.py stats --file tests/test_data.csv

echo ""
echo "--- Тест 3: Экстремальные значения ---"
python bin/analysis.py extremes --file tests/test_data.csv

echo ""
echo "--- Тест 4: Выявление трендов ---"
python bin/analysis.py trends --file tests/test_data.csv

echo ""
echo "--- Тест 5: Итоговый отчёт ---"
python bin/analysis.py report --file tests/test_data.csv

echo ""
echo "============================================================"
echo "Все тесты успешно завершены!"
echo "============================================================"
