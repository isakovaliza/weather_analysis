#!/usr/bin/env python3

class BaseWeather:
    """
    Базовый класс для работы с погодными данными.
    Содержит инкапсулированные поля и методы валидации.
    """

    ABSOLUTE_ZERO = -273.15
    MIN_HUMIDITY = 0.0
    MAX_HUMIDITY = 100.0
    MIN_PRECIPITATION = 0.0

    def __init__(self, temperature, humidity, precipitation):
        """
        Конструктор класса BaseWeather.
        :param temperature: Температура в градусах Цельсия
        :param humidity: Влажность в процентах
        :param precipitation: Количество осадков в мм
        """
        self.temperature = temperature
        self.humidity = humidity
        self.precipitation = precipitation

    @property
    def temperature(self):
        """Геттер для температуры."""
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        """Сеттер для температуры с проверкой на абсолютный ноль."""
        if value < self.ABSOLUTE_ZERO:
            raise ValueError(f"Температура не может быть ниже абсолютного нуля ({self.ABSOLUTE_ZERO}°C)")
        self._temperature = value

    @property
    def humidity(self):
        """Геттер для влажности."""
        return self._humidity

    @humidity.setter
    def humidity(self, value):
        """Сеттер для влажности с проверкой диапазона 0-100%."""
        if not (self.MIN_HUMIDITY <= value <= self.MAX_HUMIDITY):
            raise ValueError(f"Влажность должна быть в диапазоне от {self.MIN_HUMIDITY} до {self.MAX_HUMIDITY}%")
        self._humidity = value

    @property
    def precipitation(self):
        """Геттер для осадков."""
        return self._precipitation

    @precipitation.setter
    def precipitation(self, value):
        """Сеттер для осадков с проверкой на отрицательные значения."""
        if value < self.MIN_PRECIPITATION:
            raise ValueError(f"Количество осадков не может быть отрицательным")
        self._precipitation = value


class WeatherDay(BaseWeather):
    """
    Класс, описывающий погодные данные за один день.
    Наследуется от BaseWeather и добавляет поле даты.
    """

    def __init__(self, date, temperature, humidity, precipitation):
        """
        Конструктор класса WeatherDay.
        :param date: Дата измерения (строка)
        :param temperature: Температура в градусах Цельсия
        :param humidity: Влажность в процентах
        :param precipitation: Количество осадков в мм
        """
        super().__init__(temperature, humidity, precipitation)
        self.date = date

    def is_rainy(self):
        """
        Проверяет, был ли дождь в этот день.

        :return: True, если осадки больше 0, иначе False
        """
        return self.precipitation > 0

    def __str__(self):
        """
        Строковое представление объекта.
        """
        return f"Дата: {self.date}, Температура: {self.temperature}°C, Влажность: {self.humidity}%, Осадки: {self.precipitation}мм"


if __name__ == '__main__':
    pass
