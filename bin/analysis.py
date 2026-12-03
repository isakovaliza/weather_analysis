#!/usr/bin/env python3

import argparse

from weather_analysis.data_loader import load_data, load_from_api, save_data
from weather_analysis.weather_day import WeatherDay
from weather_analysis.weather_stats import WeatherStats

if __name__ == '__main__':

    parser = argparse.ArgumentParser(prog="weather-analysis",
                                     description="Утилита для анализа погодных данных, расчета статистики и выявления трендов.",
                                     epilog="Спасибо за использование!")

    subparsers = parser.add_subparsers(dest="command", help="Доступные команды")

    parser_load = subparsers.add_parser("load", help="Загрузить данные из CSV-файла")
    parser_load.add_argument("--file", type=str, required=True, help="Путь к CSV файлу")

    parser_api = subparsers.add_parser("api-load", help="Загрузить данные из API Open-Meteo")
    parser_api.add_argument("--lat", type=float, required=True, help="Широта (например, 59.93 для СПб)")
    parser_api.add_argument("--lon", type=float, required=True, help="Долгота (например, 30.31 для СПб)")
    parser_api.add_argument("--start", type=str, required=True, help="Начальная дата (YYYY-MM-DD)")
    parser_api.add_argument("--end", type=str, required=True, help="Конечная дата (YYYY-MM-DD)")
    parser_api.add_argument("--save", type=str, help="Сохранить результат в CSV-файл")

    parser_stats = subparsers.add_parser("stats", help="Подсчитать базовую статистику")
    parser_stats.add_argument("--file", type=str, required=True, help="Путь к CSV файлу")

    parser_extremes = subparsers.add_parser("extremes", help="Найти максимальные и минимальные значения")
    parser_extremes.add_argument("--file", type=str, required=True, help="Путь к CSV файлу")

    parser_trends = subparsers.add_parser("trends", help="Выявить тренды изменения погоды")
    parser_trends.add_argument("--file", type=str, required=True, help="Путь к CSV файлу")

    parser_report = subparsers.add_parser("report", help="Сформировать и вывести итоговый отчёт")
    parser_report.add_argument("--file", type=str, required=True, help="Путь к CSV файлу")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
    else:
        try:
            if args.command == "api-load":
                weather_data = load_from_api(args.lat, args.lon, args.start, args.end)

                if not weather_data:
                    print("Не удалось загрузить данные из API.")
                else:
                    print(f"Успешно загружено записей: {len(weather_data)}\n")

                    if isinstance(weather_data[0], WeatherDay):
                        print(f"Проверка типа данных успешна. Пример первой записи: {weather_data[0]}")

                    if hasattr(args, 'save') and args.save:
                        save_data(weather_data, args.save)
                        print(f"Данные также сохранены в файл {args.save}")
            else:
                if not hasattr(args, 'file') or not args.file:
                    print("Ошибка: для этой команды требуется аргумент --file")
                else:
                    weather_data = load_data(args.file)

                    if not weather_data:
                        print("Не удалось загрузить данные. Проверьте путь к файлу.")
                    else:
                        print(f"Успешно загружено записей: {len(weather_data)}\n")

                        stats = WeatherStats(weather_data)

                        if args.command == "load":
                            print("Задача 1: Данные загружены и готовы к работе.")

                            if isinstance(weather_data[0], WeatherDay):
                                print(f"Проверка типа данных успешна. Пример первой записи: {weather_data[0]}")

                            save_data(weather_data, "tests/output.csv")
                            print("Данные также сохранены в файл tests/output.csv")

                        elif args.command == "stats":
                            print("--- Базовая статистика ---")
                            print(f"Средняя температура: {stats.get_avg_temperature():.2f}°C")
                            print(f"Средняя влажность: {stats.get_avg_humidity():.2f}%")
                            print(f"Всего осадков: {stats.get_total_precipitation():.2f} мм")
                            print(f"Количество дождливых дней: {stats.get_rainy_days_count()}")

                        elif args.command == "extremes":
                            print("--- Экстремальные значения ---")
                            print(f"Максимальная температура: {stats.get_max_temperature()}°C")
                            print(f"Минимальная температура: {stats.get_min_temperature()}°C")
                            print(f"Максимальная влажность: {stats.get_max_humidity()}%")
                            print(f"Минимальная влажность: {stats.get_min_humidity()}%")

                        elif args.command == "trends":
                            print("--- Тренды ---")
                            trend = stats.detect_temperature_trend()
                            print(f"Тренд температуры: {trend}")

                        elif args.command == "report":
                            print("=== ПОЛНЫЙ ОТЧЁТ О ПОГОДЕ ===")
                            print(f"Всего дней в выборке: {len(weather_data)}")
                            print(f"Средняя температура: {stats.get_avg_temperature():.2f}°C")
                            print(f"Макс/Мин температура: {stats.get_max_temperature()}°C / {stats.get_min_temperature()}°C")
                            print(f"Тренд: {stats.detect_temperature_trend()}")
                            print("==============================")

        except Exception as e:
            print(f"Произошла ошибка: {e}")
