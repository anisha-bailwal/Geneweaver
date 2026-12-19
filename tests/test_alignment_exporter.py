
import csv
import pytest

from src.alignment_exporter import export_alignment_results


def sample_results():
    return [
        {
            "reference_id": "seq1",
            "target_id": "seq2",
            "alignment_score": 5,
            "aligned_reference": "ATGC",
            "aligned_target": "ATCC",
            "statistics": {
                "matches": 3,
                "mismatches": 1,
                "gaps": 0,
                "identity_percentage": 75.0
            }
        }
    ]


def test_export_creates_csv_file(tmp_path):
    output = tmp_path / "report.csv"

    result = export_alignment_results(
        sample_results(), str(output)
    )

    assert output.exists()
    assert result == str(output)


def test_export_writes_correct_headers(tmp_path):
    output = tmp_path / "report.csv"
    export_alignment_results(sample_results(), str(output))

    with output.open(encoding="utf-8") as file:
        headers = next(csv.reader(file))

    assert "Reference ID" in headers
    assert "Aligned Reference" in headers
    assert "Aligned Target" in headers
    assert "Alignment Length" in headers


def test_export_writes_alignment_data(tmp_path):
    output = tmp_path / "report.csv"
    export_alignment_results(sample_results(), str(output))

    with output.open(encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert rows[0]["Reference ID"] == "seq1"
    assert rows[0]["Target ID"] == "seq2"
    assert rows[0]["Alignment Score"] == "5"
    assert rows[0]["Aligned Reference"] == "ATGC"
    assert rows[0]["Aligned Target"] == "ATCC"
    assert rows[0]["Alignment Length"] == "4"


def test_empty_results_raise_error(tmp_path):
    with pytest.raises(ValueError):
        export_alignment_results([], str(tmp_path / "empty.csv"))


def test_missing_field_raises_error(tmp_path):
    invalid_result = [{"reference_id": "seq1"}]

    with pytest.raises(ValueError):
        export_alignment_results(
            invalid_result, str(tmp_path / "invalid.csv")
        )


def test_unequal_alignment_lengths_raise_error(tmp_path):
    invalid_result = sample_results()
    invalid_result[0]["aligned_target"] = "ATC"

    with pytest.raises(ValueError):
        export_alignment_results(
            invalid_result, str(tmp_path / "invalid.csv")
        )
