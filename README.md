# GeneWeaver – GPU-Accelerated CRISPR Alignment Engine

## 1. Project Overview

GeneWeaver is a Python-based genomic data processing and CRISPR alignment project designed to analyse DNA sequences, perform sequence alignment, process genomic data in parallel, and monitor system performance.

The project combines custom FASTA parsing, DNA analysis, CRISPR-related analysis, the Needleman-Wunsch alignment algorithm, Dask-based parallel processing, and automated CSV report generation.

The current implementation primarily uses CPU-based processing. GPU hardware detection is available, while actual CUDA-based GPU computation remains a future development goal.

## 2. Project Objectives

- Develop a reliable FASTA file parser for genomic data.
- Validate DNA sequences and analyse nucleotide composition.
- Calculate GC content and other DNA statistics.
- Identify CRISPR-related PAM sites and guide sequences.
- Divide genomic sequences into manageable chunks.
- Implement global DNA sequence alignment.
- Analyse alignment scores and sequence identity.
- Use Dask for parallel DNA sequence processing.
- Monitor CPU, RAM and GPU hardware information.
- Export alignment results into CSV reports.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development language |
| Dask | Parallel sequence processing |
| psutil | CPU and memory monitoring |
| CSV | Alignment report generation |
| Pytest | Automated testing |
| PowerShell CIM | GPU hardware detection |

## 4. Implemented Modules

### 4.1 FASTA Parser

The custom FASTA parser reads genomic sequences from FASTA files.

Features:
- Reads sequence identifiers and DNA sequences.
- Validates DNA bases (A, T, G and C).
- Detects duplicate sequence identifiers.
- Handles missing headers and empty sequences.
- Provides structured DNA sequence records.

### 4.2 DNA Analyzer

Analyses the composition of DNA sequences.

Features:
- Calculates sequence length.
- Counts individual nucleotide bases.
- Calculates GC content percentage.
- Generates DNA composition statistics.

### 4.3 CRISPR Analyzer

Provides CRISPR-related sequence analysis.

Features:
- Identifies PAM sites.
- Generates guide RNA-related sequence information.
- Calculates guide sequence GC content.

### 4.4 Genome Chunker

Divides large genomic sequences into smaller sections to support manageable data processing.

### 4.5 Sequence Alignment Engine

Implements the Needleman-Wunsch global alignment algorithm.

Scoring parameters:
- Match: +2
- Mismatch: -1
- Gap: -2

Features:
- Generates global sequence alignments.
- Calculates alignment scores.
- Uses dynamic programming and traceback.

### 4.6 Alignment Statistics

Calculates:
- Matches
- Mismatches
- Gaps
- Sequence identity percentage

### 4.7 Alignment Visualizers

The project includes alignment visualization and scoring matrix visualization modules to help inspect sequence alignment results.

### 4.8 Alignment Pipeline

The integrated alignment pipeline selects the first DNA sequence as the reference and aligns the remaining sequences against it.

Features:
- Processes multiple target sequences.
- Displays alignment progress.
- Calculates alignment statistics.
- Generates a final alignment report.

### 4.9 Dask Parallel Processor

Uses Dask delayed tasks and the threaded scheduler for parallel DNA analysis.

Features:
- Processes multiple DNA records.
- Calculates sequence statistics.
- Supports CPU-based parallel execution.

### 4.10 Performance Monitor

Uses psutil to monitor:
- CPU utilization.
- Total RAM.
- Used RAM.
- Available RAM.
- Memory utilization percentage.

### 4.11 GPU Monitor

Detects available GPU hardware using Windows PowerShell CIM.

The current development system detects AMD Radeon integrated graphics. Actual GPU compute support has not been verified or implemented.

### 4.12 System Dashboard

Displays system monitoring information in the terminal, including CPU usage, RAM statistics and detected GPU hardware.

### 4.13 Alignment Report Exporter

Exports alignment results into a CSV file.

Features:
- Exports reference and target sequence IDs.
- Includes aligned DNA sequences.
- Records alignment scores and alignment lengths.
- Stores matches, mismatches and gaps.
- Includes sequence identity percentages.
- Validates required fields.
- Checks alignment sequence lengths.
- Automatically creates the output directory.

**Generated report:** `data/alignment_report.csv`

## 5. Project Structure

```text
Geneweaver/
│
├── data/
│   ├── sample_sequences.fasta
│   └── alignment_report.csv
│
├── docs/
│
├── src/
│   ├── fasta_parser.py
│   ├── dna_analyzer.py
│   ├── crispr_analyzer.py
│   ├── genome_chunker.py
│   ├── genome_pipeline.py
│   ├── alignment.py
│   ├── alignment_stats.py
│   ├── alignment_visualizer.py
│   ├── alignment_matrix_visualizer.py
│   ├── alignment_pipeline.py
│   ├── alignment_exporter.py
│   ├── parallel_processor.py
│   ├── performance_monitor.py
│   ├── gpu_monitor.py
│   ├── system_dashboard.py
│   ├── benchmark.py
│   └── main.py
│
├── tests/
│   ├── test_fasta_parser.py
│   ├── test_dna_analyzer.py
│   ├── test_genome_chunker.py
│   ├── test_alignment.py
│   ├── test_alignment_stats.py
│   ├── test_alignment_visualizer.py
│   ├── test_alignment_matrix_visualizer.py
│   ├── test_gpu_monitor.py
│   ├── test_parallel_processor.py
│   ├── test_performance_monitor.py
│   ├── test_system_dashboard.py
│   ├── test_alignment_pipeline.py
│   └── test_alignment_exporter.py
│
├── README.md
└── .gitignore
```

## 6. Installation and Setup

### Requirements

- Python 3.14
- Dask
- psutil
- pytest

### Install Dependencies

```bash
pip install dask psutil pytest
```

### Run the Application

From the project root directory:

```bash
python -m src.main
```

The application reads the sample FASTA file, performs DNA analysis, executes parallel processing, aligns sequences, exports the alignment report and displays system monitoring information.

### Run Automated Tests

```bash
python -m pytest -v
```

## 7. Sample Output

The sample dataset contains 10 DNA sequences.

The integrated alignment pipeline uses `sequence_001` as the reference and aligns the remaining nine sequences against it.

The generated report includes alignment scores, aligned DNA sequences, matches, mismatches, gaps and identity percentages.

## 8. Testing and Validation

The project currently has **77 passing automated tests**.

Testing covers:

- FASTA parsing and validation.
- DNA sequence analysis.
- Genome chunking.
- Needleman-Wunsch alignment.
- Alignment statistics.
- Alignment visualizers.
- Parallel processing.
- GPU hardware detection.
- Performance monitoring.
- System dashboard.
- Alignment pipeline.
- CSV report exporting and validation.

## 9. Hardware and Implementation Limitations

The project was developed and tested on a Windows-based system with an AMD Ryzen 5 7520U processor and integrated AMD Radeon graphics.

Current implementation limitations:

- Sequence alignment is CPU-based.
- Dask parallel processing uses the threaded CPU scheduler.
- GPU hardware detection is implemented.
- Actual CUDA kernels and GPU-based alignment computation are not yet implemented.
- GPU compute support has not been verified on the development hardware.

These limitations are documented to distinguish implemented functionality from planned GPU acceleration.

## 10. Future Scope

- Implement hardware-compatible GPU acceleration.
- Explore suitable GPU computing frameworks for supported AMD hardware.
- Improve processing performance for larger genomic datasets.
- Extend parallel alignment capabilities.
- Add more detailed performance benchmarking.
- Improve monitoring of processing and hardware utilization.

## 11. Conclusion

GeneWeaver provides an integrated foundation for genomic sequence processing and CRISPR-related analysis. It combines FASTA parsing, DNA analysis, sequence alignment, parallel processing, system monitoring and automated report generation.

The project demonstrates modular Python development, algorithm implementation, automated testing and integration of multiple computational components. GPU acceleration remains an important area for future development.