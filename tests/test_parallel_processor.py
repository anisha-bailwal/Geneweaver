import pytest

from src.fasta_parser import DNASequence
from src.parallel_processor import process_sequences_parallel


def test_parallel_processing_multiple_sequences():
    records = [
        DNASequence("seq1", "ATGC"),
        DNASequence("seq2", "GGCC"),
        DNASequence("seq3", "AAAA")
    ]

    results = process_sequences_parallel(records)

    assert len(results) == 3
    assert results[0]["sequence_id"] == "seq1"
    assert results[0]["length"] == 4
    assert results[0]["base_count"] == {
        "A": 1, "T": 1, "G": 1, "C": 1
    }
    assert results[0]["gc_content"] == 50.0


def test_parallel_processing_empty_input():
    with pytest.raises(ValueError):
        process_sequences_parallel([])


def test_parallel_processing_preserves_sequence_order():
    records = [
        DNASequence("first", "AAAA"),
        DNASequence("second", "GGGG")
    ]

    results = process_sequences_parallel(records)

    assert [r["sequence_id"] for r in results] == [
        "first", "second"
    ]