\# GeneWeaver – GPU-Accelerated CRISPR Alignment Engine



\## Overview



GeneWeaver is a Python-based DNA sequence analysis and alignment project. It processes FASTA genome sequences, performs DNA analysis, identifies CRISPR-related PAM sites, and aligns DNA sequences using the Needleman-Wunsch algorithm.



The project also includes Dask-based parallel processing and a terminal-based system performance dashboard.



\## Features



\### 1. FASTA Parsing

\- Reads DNA sequences from FASTA files.

\- Extracts sequence IDs and DNA sequences.

\- Validates DNA bases.



\### 2. DNA Analysis

\- Calculates sequence length.

\- Counts A, T, G and C bases.

\- Calculates GC content.



\### 3. Genome Chunking

\- Divides large DNA sequences into smaller chunks.

\- Tracks chunk start and end positions.



\### 4. CRISPR Analysis

\- Identifies PAM sites.

\- Generates guide RNA candidates.

\- Calculates guide GC content.



\### 5. DNA Sequence Alignment

\- Implements the Needleman-Wunsch algorithm.

\- Uses match, mismatch and gap scoring.

\- Generates a scoring matrix.



\### 6. Alignment Visualization and Statistics

\- Displays aligned DNA sequences.

\- Calculates matches, mismatches and gaps.

\- Reports alignment identity percentages.

\- Visualizes the scoring matrix.



\### 7. Parallel Processing

\- Uses Dask Delayed to create independent DNA processing tasks.

\- Executes tasks using Dask's threaded scheduler.

\- Processes multiple DNA sequences.



\### 8. Performance Monitoring

\- Monitors CPU usage.

\- Reports RAM usage.

\- Detects the available GPU hardware.

\- Displays system information through a terminal dashboard.



\## Project Structure



```text

Geneweaver/

│

├── data/

│   └── sample\_sequences.fasta

│

├── docs/

│   ├── ARCHITECTURE.md

│   ├── DATASET\_GUIDE.md

│   ├── WEEK1\_DOCUMENTATION.md

│   └── ALIGNMENT\_MATRIX\_VISUALIZER.md

│

├── src/

│   ├── alignment.py

│   ├── alignment\_matrix\_visualizer.py

│   ├── alignment\_stats.py

│   ├── alignment\_visualizer.py

│   ├── benchmark.py

│   ├── crispr\_analyzer.py

│   ├── dna\_analyzer.py

│   ├── fasta\_parser.py

│   ├── genome\_chunker.py

│   ├── genome\_pipeline.py

│   ├── gpu\_monitor.py

│   ├── main.py

│   ├── parallel\_processor.py

│   ├── performance\_monitor.py

│   └── system\_dashboard.py

│

└── tests/

```



\## Requirements



\- Python 3.14

\- Dask

\- psutil

\- pytest



Install dependencies:



```bash

python -m pip install "dask\[delayed]" psutil pytest

```



\## How to Run



Run the main GeneWeaver application:



```bash

python -m src.main

```



Run the terminal performance dashboard:



```bash

python -m src.system\_dashboard

```



Run the alignment matrix visualizer:



```bash

python -m src.alignment\_matrix\_visualizer

```



\## Testing



Run all automated tests:



```bash

python -m pytest -v

```



The current test suite contains 65 passing tests.



\## Hardware and Implementation Limitations



\- DNA alignment currently uses a CPU-based Needleman-Wunsch implementation.

\- Dask parallel processing uses the threaded scheduler.

\- GPU detection is implemented, but GPU computation is not yet verified or implemented.

\- The development system uses AMD Radeon integrated graphics. NVIDIA CUDA is not supported by this hardware.

\- Biopython integration encountered a Windows Code Integrity restriction; a custom Python FASTA parser is used for the working parsing pipeline.



\## Future Scope



\- Add hardware-compatible GPU acceleration.

\- Explore supported AMD GPU computing technologies.

\- Improve parallel alignment performance.

\- Add detailed performance comparisons for different sequence sizes.

## 9. Integrated Alignment Pipeline

- Aligns multiple DNA sequences against a selected reference sequence.
- Uses the Needleman-Wunsch global alignment algorithm.
- Calculates alignment scores and sequence identity.
- Reports matches, mismatches and gaps.
- Displays alignment progress and generates a final alignment report.

## Updated Testing Status

The project currently contains 71 passing automated tests covering FASTA parsing, DNA analysis, genome chunking, sequence alignment, parallel processing, system monitoring and alignment pipeline integration.

## Current Implementation Status

The integrated application supports genomic data processing, DNA analysis, CRISPR-related analysis, CPU-based parallel processing, sequence alignment and system monitoring.

Actual CUDA-based GPU acceleration remains pending and has not been verified on the development hardware.

## 10. Alignment Report Exporter

- Exports sequence alignment results into a CSV file.
- Records reference and target sequence IDs.
- Stores alignment scores, matches, mismatches and gaps.
- Includes sequence identity percentages.
- Automatically creates the output directory when required.
- Saves the report as `data/alignment_report.csv`.

## Updated Testing Status

The project currently contains 75 passing automated tests covering sequence parsing, DNA analysis, genome chunking, alignment, parallel processing, system monitoring and CSV report exporting.


\## Conclusion



GeneWeaver combines DNA sequence processing, CRISPR-related analysis, sequence alignment, parallel CPU processing, and system monitoring in a modular Python application.



