#!/usr/bin/env python3

from .weather_day import BaseWeather

class WeatherStats(BaseWeather):
    """
    Класс для расчета статистики по погодным данным.
    Наследуется от BaseWeather и работает со списком объектов WeatherDay.
    """

    def __init__(self, weather_data):
        """
        Конструктор класса WeatherStats.
        :param weather_data: Список объектов WeatherDay
        """
        super().__init__(temperature=0.0, humidity=0.0, precipitation=0.0)
        self.weather_data = weather_data

    def get_max_temperature(self):
        """
        Находит максимальную температуру.

        :return: Максимальная температура
        """
        if not self.weather_data:
            return None
        return max(day.temperature for day in self.weather_data)

    def get_min_temperature(self):
        """
        Находит минимальную температуру.

        :return: Минимальная температура
        """
        if not self.weather_data:
            return None
        return min(day.temperature for day in self.weather_data)

    def get_avg_temperature(self):
        """
        Вычисляет среднюю температуру.

        :return: Средняя температура
        """
        if not self.weather_data:
            return None
        total = sum(day.temperature for day in self.weather_data)
        return total / len(self.weather_data)

    def get_max_humidity(self):
        """
        Находит максимальную влажность.

        :return: Максимальная влажность
        """
        if not self.weather_data:
            return None
        return max(day.humidity for day in self.weather_data)

    def get_min_humidity(self):
        """
        Находит минимальную влажность.

        :return: Минимальная влажность
        """
        if not self.weather_data:
            return None
        return min(day.humidity for day in self.weather_data)

    def get_avg_humidity(self):
        """
        Вычисляет среднюю влажность.

        :return: Средняя влажность
        """
        if not self.weather_data:
            return None
        total = sum(day.humidity for day in self.weather_data)
        return total / len(self.weather_data)

    def get_total_precipitation(self):
        """
        Вычисляет общее количество осадков.

        :return: Сумма осадков
        """
        if not self.weather_data:
            return None
        return sum(day.precipitation for day in self.weather_data)

    def get_rainy_days_count(self):
        """
        Подсчитывает количество дождливых дней.

        :return: Количество дней с осадками
        """
        if not self.weather_data:
            return 0
        return sum(1 for day in self.weather_data if day.is_rainy())

    def detect_temperature_trend(self):
        """
        Выявляет тренд изменения температуры.

        :return: Строка с описанием тренда ('растет', 'падает', 'стабильна')
        """
        if len(self.weather_data) < 2:
            return "Недостаточно данных"

        first_half = self.weather_data[:len(self.weather_data) // 2]
        second_half = self.weather_data[len(self.weather_data) // 2:]

        avg_first = sum(day.temperature for day in first_half) / len(first_half)
        avg_second = sum(day.temperature for day in second_half) / len(second_half)

        if avg_second > avg_first + 1:
            return "растет"
        elif avg_second < avg_first - 1:
            return "падает"
        else:
            return "стабильна"


if __name__ == '__main__':
    pass
