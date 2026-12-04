"""Автоматически сгенерированные тесты TemperatureConverter."""

import builtins
import pytest

from implementations.temperature_converter import TemperatureConverter


def test_to_fahrenheit_zero_temperature_1():
    """Проверка метода to_fahrenheit."""
    converter = TemperatureConverter()
    result = converter.to_fahrenheit(0)
    assert result == pytest.approx(32.0, abs=1e-9)

def test_to_fahrenheit_positive_temperature_1():
    """Проверка метода to_fahrenheit."""
    converter = TemperatureConverter()
    result = converter.to_fahrenheit(100)
    assert result == pytest.approx(212.0, abs=1e-9)

def test_to_fahrenheit_negative_temperature_1():
    """Проверка метода to_fahrenheit."""
    converter = TemperatureConverter()
    result = converter.to_fahrenheit(-40)
    assert result == pytest.approx(-40.0, abs=1e-9)

def test_to_fahrenheit_invalid_input_1():
    """Проверка метода to_fahrenheit."""
    converter = TemperatureConverter()
    with pytest.raises((builtins.TypeError, builtins.ValueError)):
        converter.to_fahrenheit('100')

def test_to_fahrenheit_invalid_input_2():
    """Проверка метода to_fahrenheit."""
    converter = TemperatureConverter()
    with pytest.raises((builtins.TypeError, builtins.ValueError)):
        converter.to_fahrenheit(None)

def test_to_kelvin_zero_temperature_1():
    """Проверка метода to_kelvin."""
    converter = TemperatureConverter()
    result = converter.to_kelvin(0)
    assert result == pytest.approx(273.15, abs=1e-9)

def test_to_kelvin_absolute_zero_1():
    """Проверка метода to_kelvin."""
    converter = TemperatureConverter()
    result = converter.to_kelvin(-273.15)
    assert result == pytest.approx(0.0, abs=1e-9)

def test_to_kelvin_invalid_input_1():
    """Проверка метода to_kelvin."""
    converter = TemperatureConverter()
    with pytest.raises((builtins.TypeError, builtins.ValueError)):
        converter.to_kelvin('100')

def test_to_kelvin_invalid_input_2():
    """Проверка метода to_kelvin."""
    converter = TemperatureConverter()
    with pytest.raises((builtins.TypeError, builtins.ValueError)):
        converter.to_kelvin(None)

def test_from_fahrenheit_freezing_point_1():
    """Проверка метода from_fahrenheit."""
    converter = TemperatureConverter()
    result = converter.from_fahrenheit(32)
    assert result == pytest.approx(0.0, abs=1e-9)

def test_from_fahrenheit_boiling_point_1():
    """Проверка метода from_fahrenheit."""
    converter = TemperatureConverter()
    result = converter.from_fahrenheit(212)
    assert result == pytest.approx(100.0, abs=1e-9)

def test_from_fahrenheit_invalid_input_1():
    """Проверка метода from_fahrenheit."""
    converter = TemperatureConverter()
    with pytest.raises((builtins.TypeError, builtins.ValueError)):
        converter.from_fahrenheit('100')

def test_from_fahrenheit_invalid_input_2():
    """Проверка метода from_fahrenheit."""
    converter = TemperatureConverter()
    with pytest.raises((builtins.TypeError, builtins.ValueError)):
        converter.from_fahrenheit(None)

def test_from_kelvin_freezing_point_1():
    """Проверка метода from_kelvin."""
    converter = TemperatureConverter()
    result = converter.from_kelvin(273.15)
    assert result == pytest.approx(0.0, abs=1e-9)

def test_from_kelvin_absolute_zero_1():
    """Проверка метода from_kelvin."""
    converter = TemperatureConverter()
    result = converter.from_kelvin(0)
    assert result == pytest.approx(-273.15, abs=1e-9)

def test_from_kelvin_invalid_input_1():
    """Проверка метода from_kelvin."""
    converter = TemperatureConverter()
    with pytest.raises((builtins.TypeError, builtins.ValueError)):
        converter.from_kelvin('100')

def test_from_kelvin_invalid_input_2():
    """Проверка метода from_kelvin."""
    converter = TemperatureConverter()
    with pytest.raises((builtins.TypeError, builtins.ValueError)):
        converter.from_kelvin(None)
