"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""
import pytest
import copy
from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)

@pytest.mark.parametrize("a, b", [
    ("14:21", 861),
    ("08:05", 485),
    ("23:59", 1439),
    ("0:0", 0),
])
def test_parse_time_regular_time(a,b):
    assert parse_time(a) == b

def test_parse_stupid_input():
    with pytest.raises(ValueError):
        assert parse_time("hallo")

def test_parse_out_of_bounds():
    with pytest.raises(ValueError):
        assert parse_time("24:00")
        
def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)
    
def test_parse_measurement_lot_of_whitespaces():
    assert parse_measurement("  Köln  ;  14:21  ;  21.7  ") == ("Köln", 861, 21.7)
    
def test_parse_measurement_stupid_line():
    with pytest.raises(ValueError):
        assert parse_measurement("asdhubn edf")
        
def test_parse_measurement_without_float():
    with pytest.raises(ValueError):
        assert parse_measurement("Köln;14:21;217.23.32")
    
def test_parse_measurement_too_many_semicolons():
    with pytest.raises(ValueError):
        assert parse_measurement("Köln;14:21;21.7;")
        
def test_parse_measurement_no_semicolons():
    with pytest.raises(ValueError):
        assert parse_measurement("Köln,14:21,21.7;")

def test_filter_by_temperature_wrong_boundaries():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]
    with pytest.raises(ValueError):
        assert filter_by_temperature(measurements, 152.0, 20.0)
    
def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]
    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]
    
def test_filter_by_temperature_includes_borders():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]
    assert filter_by_temperature(measurements, 10.0, 18.5) == [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5)
    ]
    assert type(filter_by_temperature(measurements,1,59)) == list
    
def test_filter_by_temperature_multiple_same_measures():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
        ("Köln", 600, 10.0),
        ("Köln", 600, 10.0),
    ]
    kopieren = copy.deepcopy(measurements)
    assert filter_by_temperature(measurements, 10.0, 15.5) == [
        ("Köln", 600, 10.0),
        ("Köln", 600, 10.0),
        ("Köln", 600, 10.0)
    ]
    assert measurements == kopieren
    

def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]
    kopieren = copy.deepcopy(measurements)
    assert average_temperature(measurements, "Köln") == 15.0
    assert measurements == kopieren

def test_average_temperature_stupid_input():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]
    with pytest.raises(ValueError):
        assert average_temperature(measurements, "Kölln")
        assert average_temperature(measurements, "köln")


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]
    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)

def test_hottest_measurement_with_multiple_max():
    measurements = [
        ("Köln", 600, 25.5),
        ("Düsseldorf", 120, 25.5),
        ("Bonn", 120, 25.5),
    ]
    assert hottest_measurement(measurements) == ("Düsseldorf", 120, 25.5)

def test_average_fucked_up_list():
    measurements = [
        (500, 600, 25.5),
        ("Düsseldorf", 120, 25.5),
        ("Bonn", 120, 25.5),
    ]
    with pytest.raises(ValueError):
        assert average_temperature(measurements, "Köln")


def test_hottest_measurement_with_unique_maximum():
    measurements = [
    ]
    with pytest.raises(ValueError):
        assert hottest_measurement(measurements)