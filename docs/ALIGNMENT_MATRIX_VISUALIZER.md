\# Alignment Matrix Visualizer



\## 1. Introduction

The Alignment Matrix Visualizer is an additional feature of the GeneWeaver project. It displays the scoring matrix generated during DNA sequence alignment using the Needleman-Wunsch algorithm.



It helps users understand how two DNA sequences are compared step by step.



\## 2. Objectives

\- To generate a scoring matrix for two DNA sequences.

\- To display alignment scores in a structured table.

\- To make the Needleman-Wunsch algorithm easier to understand.

\- To show the final alignment score.



\## 3. Implementation Details



The feature is implemented in:



`src/alignment\_matrix\_visualizer.py`



It reuses functions from `src/alignment.py`.



\### Main Functions



\*\*1. get\_scoring\_matrix()\*\*



Creates and returns the scoring matrix for the given DNA sequences.



\*\*2. format\_scoring\_matrix()\*\*



Formats the scoring matrix into a readable table.



\*\*3. visualize\_scoring\_matrix()\*\*



Combines matrix generation and formatting to produce the complete output.



\## 4. Working Principle



The visualizer follows these steps:



1\. Takes two DNA sequences as input.

2\. Creates a matrix based on the lengths of both sequences.

3\. Initializes the first row and column using gap penalties.

4\. Fills the matrix using match, mismatch, and gap scores.

5\. Displays the completed scoring matrix.



\## 5. Example Output



Input:



\- Sequence 1: ATGC

\- Sequence 2: ATCC



Output:



\- Matrix Size: 5 x 5

\- Final Alignment Score: 5



The final score is stored in the bottom-right cell of the scoring matrix.



\## 6. Testing



Automated tests are implemented in:



`tests/test\_alignment\_matrix\_visualizer.py`



The tests verify:



\- Matrix dimensions.

\- Correct final alignment score.

\- Matrix initialization.

\- Matrix formatting.

\- Display of input sequences.

\- Handling of invalid matrix dimensions.



\## 7. Conclusion



The Alignment Matrix Visualizer makes the DNA alignment process easier to understand by displaying the intermediate scoring matrix. It improves the presentation and interpretability of the Needleman-Wunsch alignment algorithm in GeneWeaver.

