from src.performance_monitor import (
    get_cpu_usage,
    get_memory_usage,
    get_system_report
)


def test_cpu_usage_range():
    usage = get_cpu_usage()

    assert 0 <= usage <= 100


def test_memory_usage_values():
    memory = get_memory_usage()

    assert memory["total_gb"] > 0
    assert memory["used_gb"] >= 0
    assert memory["available_gb"] >= 0
    assert 0 <= memory["percentage"] <= 100


def test_system_report():
    report = get_system_report()

    assert "cpu_usage" in report
    assert "memory" in report