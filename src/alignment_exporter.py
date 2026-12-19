
import csv
from pathlib import Path


def export_alignment_results(
    results,
    output_file="data/alignment_report.csv"
):
    if not results:
        raise ValueError("No alignment results to export")

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    required_fields = [
        "reference_id",
        "target_id",
        "alignment_score",
        "aligned_reference",
        "aligned_target",
        "statistics"
    ]

    columns = [
        "Reference ID",
        "Target ID",
        "Alignment Score",
        "Aligned Reference",
        "Aligned Target",
        "Alignment Length",
        "Matches",
        "Mismatches",
        "Gaps",
        "Identity Percentage"
    ]

    with output_path.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)
        writer.writerow(columns)

        for result in results:

            for field in required_fields:
                if field not in result:
                    raise ValueError(
                        f"Missing required field: {field}"
                    )

            reference = result["aligned_reference"]
            target = result["aligned_target"]

            if len(reference) != len(target):
                raise ValueError(
                    "Aligned sequences must have equal lengths"
                )

            stats = result["statistics"]

            writer.writerow([
                result["reference_id"],
                result["target_id"],
                result["alignment_score"],
                reference,
                target,
                len(reference),
                stats["matches"],
                stats["mismatches"],
                stats["gaps"],
                stats["identity_percentage"]
            ])

    return str(output_path)
