from src.system_dashboard import display_dashboard


def test_dashboard_displays_all_sections(capsys):
    display_dashboard()

    output = capsys.readouterr().out

    assert "GENEWEAVER SYSTEM DASHBOARD" in output
    assert "CPU PERFORMANCE" in output
    assert "MEMORY PERFORMANCE" in output
    assert "GPU INFORMATION" in output


def test_dashboard_displays_gpu_name(capsys):
    display_dashboard()

    output = capsys.readouterr().out

    assert "GPU Name:" in output
    assert "GPU Detected:" in output