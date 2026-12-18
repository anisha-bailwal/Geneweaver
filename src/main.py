

from src.fasta_parser import parse_fasta
from src.parallel_processor import process_sequences_parallel
from src.system_dashboard import display_dashboard
from src.alignment_pipeline import (
    align_sequences,
    display_alignment_report
)
from src.alignment_exporter import export_alignment_results


def main():
    fasta_file = "data/sample_sequences.fasta"

    records = parse_fasta(fasta_file)

    print("=" * 45)
    print("          GENEWEAVER REPORT")
    print("=" * 45)

    print(f"Total sequences: {len(records)}")

    print("\nDNA SEQUENCE ANALYSIS")
    print("-" * 45)

    for record in records:
        print(f"\nSequence ID: {record.sequence_id}")
        print(f"Sequence: {record.sequence}")

    print("\nDASK PARALLEL PROCESSING")
    print("-" * 45)

    results = process_sequences_parallel(records)

    for result in results:
        print(f"\nSequence ID: {result['sequence_id']}")
        print(f"Length: {result['length']}")
        print(f"Base Count: {result['base_count']}")
        print(f"GC Content: {result['gc_content']:.2f}%")

    if len(records) >= 2:
        alignment_results = align_sequences(records)
        display_alignment_report(alignment_results)

        report_file = export_alignment_results(alignment_results)
        print(f"\nAlignment report exported to: {report_file}")

    else:
        print("\nAlignment skipped: at least two sequences are required.")

    display_dashboard()


if __name__ == "__main__":
    main()
