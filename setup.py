#!/usr/bin/env python3

from setuptools import setup, find_packages

setup(
    name='weather_analysis',
    version='0.0.2',
    packages=find_packages("."),
    scripts=['bin/weather_analysis.py'],
    url='https://github.com/isakovaliza/weather_analysis',
    license='Apache-2.0',
    author='Isakova Elizaveta',
    author_email='isakova.ea@edu.spbstu.ru',
    description='Курсовая работа "Анализ погоды"',
    include_package_data=False,
    package_data={},
    install_requires=[],
)
