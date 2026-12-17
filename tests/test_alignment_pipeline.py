
import pytest

from src.fasta_parser import DNASequence
from src.alignment_pipeline import align_sequences


def sample_records():
    return [
        DNASequence("seq1", "ATGC"),
        DNASequence("seq2", "ATCC"),
        DNASequence("seq3", "ATGA")
    ]


def test_align_sequences_returns_correct_count():
    results = align_sequences(sample_records())
    assert len(results) == 2


def test_alignment_contains_sequence_ids():
    results = align_sequences(sample_records())

    assert results[0]["reference_id"] == "seq1"
    assert results[0]["target_id"] == "seq2"


def test_alignment_contains_score_and_statistics():
    results = align_sequences(sample_records())

    assert isinstance(results[0]["alignment_score"], int)
    assert "identity_percentage" in results[0]["statistics"]


def test_alignment_sequences_have_equal_length():
    results = align_sequences(sample_records())

    for result in results:
        assert len(result["aligned_reference"]) == len(
            result["aligned_target"]
        )


def test_empty_records_raise_error():
    with pytest.raises(ValueError):
        align_sequences([])


def test_single_record_raises_error():
    records = [DNASequence("seq1", "ATGC")]

    with pytest.raises(ValueError):
        align_sequences(records)
