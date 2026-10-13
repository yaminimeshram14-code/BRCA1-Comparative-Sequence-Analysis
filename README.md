# Comparative Sequence Analysis of BRCA1 Gene Across Mammalian Species

## 1. Introduction

BRCA1 (BRCA1 DNA repair associated) is a gene involved in DNA repair and maintenance of genomic stability. In this project, the BRCA1 nucleotide sequences of human, chimpanzee, mouse, and rat were compared using bioinformatics tools and sequence analysis methods.

## 2. Aim

To perform a comparative sequence analysis of the BRCA1 gene from human, chimpanzee, mouse, and rat using bioinformatics tools.

## 3. Objectives

- Retrieve BRCA1 nucleotide sequences from NCBI.
- Analyze nucleotide composition (A, T, G, and C).
- Calculate GC content.
- Perform BLASTn analysis.
- Perform pairwise sequence alignment.
- Calculate sequence identity between human BRCA1 and the selected organisms.
- Compare BRCA1 sequences across the four organisms.

## 4. Organisms Studied

| Common Name | Scientific Name | Accession Number |
|---|---|---|
| Human | Homo sapiens | NM_007294.4 |
| Chimpanzee | Pan troglodytes | NM_001045493.1 |
| Mouse | Mus musculus | NM_009764.3 |
| Rat | Rattus norvegicus | NM_012514.2 |

## 5. Tools and Technologies

- Python
- Biopython
- NCBI
- NCBI BLASTn
- VS Code

## 6. Methodology

Sequence retrieval from NCBI  
↓  
FASTA sequence preparation  
↓  
Nucleotide composition analysis  
↓  
GC content calculation  
↓  
BLASTn analysis  
↓  
Pairwise sequence alignment  
↓  
Sequence identity calculation  
↓  
Comparison of BRCA1 sequences

## 7. Sequence Retrieval

BRCA1 nucleotide sequences were retrieved from NCBI in FASTA format for human, chimpanzee, mouse, and rat.

The human BRCA1 sequence was used as the reference sequence for comparative analysis.

## 8. Nucleotide Composition and GC Content

The sequences were analyzed using Python and Biopython to determine the number of A, T, G, and C nucleotides.

GC content was calculated as the percentage of G and C nucleotides in each sequence.

## 9. BLASTn Analysis

BLASTn analysis was performed using the NCBI BLAST web interface. The human BRCA1 nucleotide sequence was used as the query sequence and compared with BRCA1 sequences from chimpanzee, mouse, and rat.

The BLASTn results were used to examine sequence similarity and query coverage.

### NCBI BLASTn Results

| Species | Accession ID | Percent Identity | Query Coverage | E-value |
|---|---|---:|---:|---:|
| Chimpanzee | NM_001045493.1 | 87.66% | 51% | 0.0 |
| Mouse | NM_009764.3 | 75.50% | 36% | 0.0 |
| Rat | NM_012514.2 | 73.35% | 36% | 0.0 |

## BLASTn photo
### Chimpanzee BLASTn Result
![Chimpanzee BLASTn Result](images/chimpanzee.png)

### Mouse BLASTn Result
![Mouse BLASTn Result](images/mouse.png)

### Rat BLASTn Result
![Rat BLASTn Result](images/rat.png)

## 10. Pairwise Sequence Alignment

Pairwise sequence alignment was performed using Biopython to compare the human BRCA1 sequence with chimpanzee, mouse, and rat BRCA1 sequences.

## 11. Sequence Identity Results

| Comparison | Sequence Identity |
|---|---:|
| Human vs Chimpanzee | 99.28% |
| Human vs Mouse | 75.86% |
| Human vs Rat | 75.68% |

## 12. Results

The analysis showed the highest sequence identity between human and chimpanzee BRCA1, while the mouse and rat sequences showed lower identity compared with the human sequence.

Detailed alignment results are available in the Results folder.

## 13. Conclusion

This project demonstrates a basic bioinformatics workflow for comparative analysis of the BRCA1 gene across different mammalian species.

The workflow included sequence retrieval, nucleotide composition analysis, GC content calculation, BLASTn analysis, pairwise sequence alignment, and sequence identity calculation.


## 14.. Project Structure
text
BRCA1_Comparative_seq_analysis/
│
├── README.md
├── Data/
│   ├── BRCA1.fasta
│   ├── Chimpanzee_Brca1.fasta
│   ├── mouse_Brca1.fasta
│   └── Rat_Brca1.fasta
│
├── Scripts/
│   ├── python_analysis.py
│   └── sequence_alignment_identity.py
│
├── Results/
│   └── alignment_results.txt
│
└── Images/

## 15. References

- NCBI Gene Database
- NCBI BLAST
- Biopython Documentation