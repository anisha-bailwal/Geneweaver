
from dask import delayed, compute

from src.dna_analyzer import (
    calculate_length,
    count_bases,
    calculate_gc_content
)


@delayed
def process_sequence(sequence_record):
    sequence = sequence_record.sequence

    return {
        "sequence_id": sequence_record.sequence_id,
        "length": calculate_length(sequence),
        "base_count": count_bases(sequence),
        "gc_content": calculate_gc_content(sequence)
    }


def process_sequences_parallel(records):
    if not records:
        raise ValueError("No DNA sequences provided")

    tasks = [
        process_sequence(record)
        for record in records
    ]

    results = compute(*tasks, scheduler="threads")

    return list(results)


if __name__ == "__main__":
    from src.fasta_parser import parse_fasta

    records = parse_fasta("data/sample_sequences.fasta")

    results = process_sequences_parallel(records)

    print("GENEWEAVER PARALLEL PROCESSING REPORT")
    print("=" * 40)

    for result in results:
        print(f"\nSequence ID: {result['sequence_id']}")
        print(f"Length: {result['length']}")
        print(f"Base Count: {result['base_count']}")
        print(f"GC Content: {result['gc_content']:.2f}%")
