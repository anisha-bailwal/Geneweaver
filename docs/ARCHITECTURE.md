\# GeneWeaver – System Architecture



\## 1. Project Overview



GeneWeaver is a Python-based DNA sequence analysis and CRISPR alignment engine. It processes FASTA files, analyzes DNA sequences, identifies CRISPR PAM sites, performs sequence alignment, and monitors system resources.



\## 2. System Workflow



1\. \*\*FASTA Input:\*\* Reads DNA sequences from FASTA files using a custom Python parser.

2\. \*\*DNA Analysis:\*\* Calculates sequence length, nucleotide counts, and GC content.

3\. \*\*Genome Chunking:\*\* Divides long DNA sequences into smaller manageable chunks.

4\. \*\*CRISPR Analysis:\*\* Detects PAM sites and generates guide RNA candidates.

5\. \*\*Sequence Alignment:\*\* Uses the Needleman-Wunsch algorithm for global sequence alignment.

6\. \*\*Parallel Processing:\*\* Uses Dask with a threaded scheduler to process sequence analysis tasks.

7\. \*\*Performance Monitoring:\*\* Collects CPU and RAM usage using psutil.

8\. \*\*GPU Detection:\*\* Detects the installed GPU and reports its availability. GPU computation is not currently implemented.

9\. \*\*Terminal Dashboard:\*\* Displays system resource information and processing status.



\## 3. Main Components



| Module | Responsibility |

|---|---|

| fasta\_parser.py | Reads and validates FASTA sequences |

| dna\_analyzer.py | DNA validation, base counts, and GC content |

| genome\_chunker.py | Splits sequences into chunks |

| crispr\_analyzer.py | PAM detection and guide RNA analysis |

| alignment.py | Needleman-Wunsch alignment |

| alignment\_stats.py | Calculates alignment statistics |

| alignment\_visualizer.py | Displays aligned sequences |

| alignment\_matrix\_visualizer.py | Displays the scoring matrix |

| parallel\_processor.py | Parallel DNA analysis using Dask |

| performance\_monitor.py | CPU and memory monitoring |

| gpu\_monitor.py | Detects GPU hardware |

| system\_dashboard.py | Displays system information |

| main.py | Runs the integrated analysis pipeline |



\## 4. Processing Architecture



The project follows a modular architecture. Each module performs a separate task and can be tested independently.



The main pipeline reads FASTA records, sends them for DNA analysis, processes the records using Dask, and displays the results with system monitoring information.



\## 5. Technologies Used



\- Python 3.14

\- Dask

\- psutil

\- pytest

\- Custom FASTA parsing

\- Needleman-Wunsch algorithm



\## 6. Hardware and GPU Limitations



The development system uses an AMD Radeon integrated GPU. The current implementation detects GPU hardware but does not perform GPU-based computation.



Dask currently uses CPU threads for parallel processing. Actual GPU acceleration requires a compatible GPU computing environment and remains future work.



\## 7. Testing



The project uses pytest for automated testing. The latest reported test run completed with \*\*65 tests passed\*\*.



\## 8. Future Improvements



\- Implement GPU acceleration on compatible hardware.

\- Improve parallel sequence alignment.

\- Add larger genome datasets for benchmarking.

\- Improve performance and memory monitoring.

