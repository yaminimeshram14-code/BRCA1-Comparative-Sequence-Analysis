from pathlib import Path
from Bio.Seq import Seq
from Bio import SeqIO

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# FASTA file path
human_file = project_folder / "Data" / "BRCA1.fasta"

record = SeqIO.read(human_file, "fasta")

print(record.id)
print(record.description)
print(len(record))
print(record.seq)
