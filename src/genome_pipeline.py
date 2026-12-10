from src.fasta_parser import parse_fasta


def parse_genome_fasta(file_path):
    """
    Parse a genome FASTA file using GeneWeaver's custom FASTA parser.
    """
    records = parse_fasta(file_path)

    if not records:
        raise ValueError("No genome sequences found")

    return records