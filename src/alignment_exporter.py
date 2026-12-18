
import csv
from pathlib import Path


def export_alignment_results(results, output_file="data/alignment_report.csv"):
    if not results:
        raise ValueError("No alignment results to export")

    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Reference ID",
            "Target ID",
            "Alignment Score",
            "Matches",
            "Mismatches",
            "Gaps",
            "Identity Percentage"
        ])

        for result in results:
            stats = result["statistics"]

            writer.writerow([
                result["reference_id"],
                result["target_id"],
                result["alignment_score"],
                stats["matches"],
                stats["mismatches"],
                stats["gaps"],
                stats["identity_percentage"]
            ])

    return str(output_path)
