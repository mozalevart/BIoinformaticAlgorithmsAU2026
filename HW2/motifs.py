import random



def random_motifs(
    dna: list[str], k: int, rng: random.Random
) -> list[str]:
    """Select one random k-mer from every DNA string."""
    motifs = []
    for text in dna:
        start = rng.randrange(len(text) - k + 1)
        motifs.append(text[start:start + k])
    return motifs

