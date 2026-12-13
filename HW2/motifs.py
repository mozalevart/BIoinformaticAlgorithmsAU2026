import random
from math import exp, log

BASES = "ACGT"

def random_motifs(
    dna: list[str], k: int, rng: random.Random
) -> list[str]:
    """Select one random k-mer from every DNA string."""
    motifs = []
    for text in dna:
        start = rng.randrange(len(text) - k + 1)
        motifs.append(text[start:start + k])
    return motifs


def profile_randomly_generated_kmer(
    text: str,
    k: int,
    profile: dict[str, list[float]],
    rng: random.Random,
) -> str:
    """Sample a k-mer proportionally to its profile probability."""
    windows = [text[i:i + k] for i in range(len(text) - k + 1)]
    log_profile = {
        base: [log(p) if p > 0 else float("-inf") for p in profile[base]]
        for base in BASES
    }
    log_weights = [
        sum(log_profile[base][j] for j, base in enumerate(window))
        for window in windows
    ]

    largest = max(log_weights)
    if largest == float("-inf"):
        raise ValueError("All windows have zero probability")
    weights = [exp(weight - largest) for weight in log_weights]

    return rng.choices(windows, weights=weights, k=1)[0]
