import pytest

from src.alignment_quality import (
    classify_alignment,
    calculate_average_identity
)

def test_high_quality():
    assert classify_alignment(95) == "High"

def test_moderate_quality():
    assert classify_alignment(80) == "Moderate"

def test_low_quality():
    assert classify_alignment(60) == "Low"

def test_invalid_identity():
    with pytest.raises(ValueError):
        classify_alignment(110)

def test_average_identity():
    results = [
        {"statistics": {"identity_percentage": 90}},
        {"statistics": {"identity_percentage": 80}}
    ]

    assert calculate_average_identity(results) == 85.0

def test_empty_results():
    with pytest.raises(ValueError):
        calculate_average_identity([])