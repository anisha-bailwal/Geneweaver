from src.gpu_monitor import get_gpu_info


def test_gpu_info_structure():
    info = get_gpu_info()

    assert "available" in info
    assert "name" in info
    assert "status" in info


def test_gpu_detection_values():
    info = get_gpu_info()

    assert isinstance(info["available"], bool)
    assert isinstance(info["name"], str)
    assert isinstance(info["status"], str)


def test_gpu_name_not_empty_when_detected():
    info = get_gpu_info()

    if info["available"]:
        assert info["name"].strip() != ""