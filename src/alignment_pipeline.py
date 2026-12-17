
from src.alignment import needleman_wunsch
from src.alignment_stats import calculate_alignment_stats


def align_sequences(records):
    if len(records) < 2:
        raise ValueError("At least two DNA sequences are required")

    reference = records[0]
    results = []

    total = len(records) - 1

    print("\nGENEWEAVER ALIGNMENT PIPELINE")
    print("=" * 45)
    print(f"Reference sequence: {reference.sequence_id}")
    print(f"Sequences to align: {total}")
    print("-" * 45)

    for index, target in enumerate(records[1:], start=1):
        aligned1, aligned2, score = needleman_wunsch(
            reference.sequence,
            target.sequence
        )

        stats = calculate_alignment_stats(
            aligned1,
            aligned2
        )

        result = {
            "reference_id": reference.sequence_id,
            "target_id": target.sequence_id,
            "aligned_reference": aligned1,
            "aligned_target": aligned2,
            "alignment_score": score,
            "statistics": stats
        }

        results.append(result)

        progress = (index / total) * 100

        print(
            f"Progress: {index}/{total} "
            f"({progress:.1f}%) - "
            f"{target.sequence_id} completed"
        )

    return results


def display_alignment_report(results):
    print("\nFINAL ALIGNMENT REPORT")
    print("=" * 45)

    for result in results:
        stats = result["statistics"]

        print(f"\nReference: {result['reference_id']}")
        print(f"Target: {result['target_id']}")
        print(f"Alignment score: {result['alignment_score']}")
        print(f"Aligned reference: {result['aligned_reference']}")
        print(f"Aligned target:    {result['aligned_target']}")
        print(f"Matches: {stats['matches']}")
        print(f"Mismatches: {stats['mismatches']}")
        print(f"Gaps: {stats['gaps']}")
        print(
            f"Sequence identity: "
            f"{stats['identity_percentage']}%"
        )

    print("\n" + "=" * 45)
    print(f"Total alignments completed: {len(results)}")
