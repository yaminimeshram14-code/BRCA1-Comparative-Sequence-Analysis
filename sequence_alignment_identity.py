from pathlib import Path
from Bio import SeqIO
from Bio.Align import PairwiseAligner


# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# FASTA files are inside the Data folder
human_file = project_folder / "Data" / "BRCA1.fasta"
chimpanzee_file = project_folder / "Data" / "Chimpanzee_Brca1.fasta"
mouse_file = project_folder / "Data" / "mouse_Brca1.fasta"
rat_file = project_folder / "Data" / "Rat_Brca1.fasta"

# Read sequences
human = SeqIO.read(human_file, "fasta")
chimpanzee = SeqIO.read(chimpanzee_file, "fasta")
mouse = SeqIO.read(mouse_file, "fasta")
rat = SeqIO.read(rat_file, "fasta")


# Pairwise alignment settings
aligner = PairwiseAligner()

aligner.mode = "global"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -5
aligner.extend_gap_score = -0.5


# Perform pairwise alignment
def perform_alignment(query, subject, name):

    alignment = aligner.align(query.seq, subject.seq)[0]

    # Save alignment results inside Results folder
    results_file = project_folder / "Results" / "alignment_results.txt"

    with open(results_file, "a") as file:
        file.write(f"\nAlignment: {name}\n")
        file.write(f"Alignment Score: {alignment.score}\n")
        file.write(str(alignment) + "\n")

    print(f"Alignment completed: {name}")


# Perform alignments
perform_alignment(human, chimpanzee, "Human vs Chimpanzee")
perform_alignment(human, mouse, "Human vs Mouse")
perform_alignment(human, rat, "Human vs Rat")


# Calculate sequence identity
def calculate_identity(query, subject, name):

    alignment = aligner.align(query.seq, subject.seq)[0]

    aligned_query = alignment.aligned[0]
    aligned_subject = alignment.aligned[1]

    identical = 0
    total = 0

    for (q_start, q_end), (s_start, s_end) in zip(
        aligned_query, aligned_subject
    ):

        q_seq = query.seq[q_start:q_end]
        s_seq = subject.seq[s_start:s_end]

        for q, s in zip(q_seq, s_seq):
            total += 1

            if q == s:
                identical += 1

    if total > 0:
        identity = (identical / total) * 100
    else:
        identity = 0

    print(f"\n{name}")
    print("Identical positions:", identical)
    print("Aligned positions compared:", total)
    print("Percentage identity:", round(identity, 2), "%")


# Calculate identity
calculate_identity(human, chimpanzee, "Human vs Chimpanzee")
calculate_identity(human, mouse, "Human vs Mouse")
calculate_identity(human, rat, "Human vs Rat")


# Print sequence information
print("\nSequence Information")

print("Human:")
print("Record ID:", human.id)
print("Description:", human.description)
print("Sequence length:", len(human.seq), "bp")

print("\nChimpanzee:")
print("Record ID:", chimpanzee.id)
print("Description:", chimpanzee.description)
print("Sequence length:", len(chimpanzee.seq), "bp")

print("\nMouse:")
print("Record ID:", mouse.id)
print("Description:", mouse.description)
print("Sequence length:", len(mouse.seq), "bp")

print("\nRat:")
print("Record ID:", rat.id)
print("Description:", rat.description)
print("Sequence length:", len(rat.seq), "bp")